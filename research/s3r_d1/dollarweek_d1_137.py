"""DOLLARWEEK: broad dollar observed in weekly release groups."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import daily,DAY,END


from research.s3r_d1.anchormark_d1 import record
from research.s3r_exotic.dollarpulse_h1_211 import source,PIN,URL

PROTOCOL="c64d7cc8559c83ff8bd736369fa6e96637ca4d72"
CONTROLS=("additive","local","older")


def overlay(x,q,train,score,eligible,y):
    base=q[score].copy()
    a=train&eligible
    b=score&eligible
    if a.sum()<90 or not b.any():
        return base
    scale=np.maximum(1.,x[a].std(0))
    mean=x[a].mean(0)
    design=(x[a]-mean)/scale
    fit=np.linalg.solve(design.T@design/a.sum()+.1*np.eye(x.shape[1]),design.T@(y[a]-q[a])/a.sum())
    z=(x[b]-mean)/scale
    base[eligible[score]]=np.clip(q[b]+.5*(z@fit),0,1)
    return base


def check():
    t=np.arange(102)
    x=np.c_[np.sin(t),np.cos(t)]
    q=.5+np.sin(t)*.05
    y=t%3==0
    use=t!=101
    p=overlay(x,q,t<95,t>=95,use,y)
    assert p[-1]==q[-1]
    y[95:]=~y[95:]
    np.testing.assert_array_equal(p,overlay(x,q,t<95,t>=95,use,y))
    np.testing.assert_array_equal(q[95:],overlay(x,q,t<10,t>=95,use,y))


def monday(t):
    return ((t//DAY+3)//7*7-3)*DAY


def weeks(t,p):
    group=monday(t)
    return {i:(t[group==i][0],t[group==i][-1],np.round(np.log(p[group==i][-1]/p[group==i][0]),12))
            for i,n in zip(*np.unique(group,return_counts=True)) if n>=3}


def glyph(current,prev,side):
    r=np.clip(100*np.array([current,current-prev]),-3.,3.)
    return np.r_[r,r*side]


def arms(origins,t,p,spot,first):
    tape=weeks(t,p)
    feats=[]
    for o in origins:
        k=monday(o-10*DAY)
        idx=[k,k-7*DAY,k-28*DAY,k-35*DAY]
        if o<first or not all(i in tape for i in idx) or not all(j in spot for j in (o,o-DAY)):
            feats.append(np.full((3,4),np.nan))
            continue
        a,b,c,d=[tape[i] for i in idx]
        ix=[a[0],a[1],b[0],b[1]]
        if not all(j in spot for j in ix):
            feats.append(np.full((3,4),np.nan));continue
        side=np.sign(np.round(np.log(spot[o]/spot[o-DAY]),12))
        s,h=[np.round(np.log(spot[z[1]]/spot[z[0]]),12) for z in (a,b)]
        feats.append(np.stack([glyph(a[2],b[2],side),glyph(s,h,side),glyph(c[2],d[2],side)]))
    z=np.stack(feats)
    return {k:z[:,i] for i,k in enumerate(("dollarweek","local","older"))},np.isfinite(z).all(axis=(1,2))


def check_arms():
    t=np.arange(98,dtype=np.int64)*DAY-3*DAY
    p=np.exp(np.cumsum(.01*np.sin(np.arange(len(t))*.25)))
    b={k:v for k,v in zip(t,p)}
    o=np.array([t[7*8]+10*DAY])
    assert monday(o[0]-10*DAY)==t[7*8]
    a,ok=arms(o,t,p,b,0)
    assert ok.all() and not np.allclose(a["dollarweek"],a["older"])
    p[t>=t[7*9]]*=30.
    g,ok=arms(o,t,p*17,{k:v*56 for k,v in b.items()},0)
    for k in a:
        np.testing.assert_array_equal(a[k],g[k])
    keep=monday(t)!=t[7*8]
    assert not arms(o,t[keep],p[keep],b,0)[1].any()


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    out["paired_month"]={k:dict(delta=score["dollarweek"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["dollarweek"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["dollarweek"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    date,path=daily(ts,p)
    spot=dict(zip(date,path[:,-1]))
    macro_t,macro_p=source(private)
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,macro_t,macro_p,spot,int(np.datetime64("2019-02-01","s").astype(int)))
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*inp)}
    all_t=[];all_y=[];all_prior=[];folds={}
    for ym in np.unique(month(when)):
        a,b=[int(v.astype("datetime64[s]").astype(int)) for v in (ym,ym+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        n=int((train&eligible).sum())
        if n>=90:
            adjust |= score&eligible
        prior=p_all[score]
        pp={"constant":prior.copy(),"additive":base[score]}
        for k,f in inp.items():
            pp[k]=overlay(f,base,train,score,eligible,full_y)
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(ym)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":float(prior[0]),"matched_training_n":n,"matched_test_n":int((score&eligible).sum()),
            "last_calibration_label":int(when[train].max()) if train.any() else None,
            "scores":{k:dict(ba=float(ba(confusion(full_y[score],p,prior).sum(0))),brier=float(np.mean((p-full_y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(full_y[score]);all_prior.append(prior)
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    joined=report(when,y,p0,pp)
    focused=report(when[adjust],y[adjust],p0[adjust],{k:v[adjust] for k,v in pp.items()}) if adjust.any() else dict(n=0)
    for k in inp:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["dollarweek"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["dollarweek"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,macro_sha256=PIN,macro_url=URL,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(dict(pooled=joined,adjustable=focused,n_eligible=int(eligible.sum())),sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.private,cli.root)
