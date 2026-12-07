"""BULKTAIL: amplitude-rank weighting during training only."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY,END


from research.s3r_d1.anchormark_d1 import record
PROTOCOL="e88addd979362d4422dc8a050fa91916a5e5d230"
CONTROLS=("additive","ordinary","inverse")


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


from research.s3r_d1.compass_d1 import daily


def rank(x):
    sx=np.sort(x)
    return (np.searchsorted(sx,x,"left")+np.searchsorted(sx,x,"right"))/(2*len(sx))


def weights(x,q,train,score,y,ampl,kind):
    a=x[train]
    if len(a)<90: return q[score].copy()
    center=a.mean(0)
    scale=np.maximum(1.,a.std(0))
    z=(a-center)/scale
    w=np.ones(len(a))
    if kind!="ordinary":
        a=rank(ampl[train])
        w=.5+a if kind=="bulktail" else 1.5-a
    h=z.T@(z*w[:,None])/w.sum()
    b=z.T@((y[train]-q[train])*w)/w.sum()
    fit=np.linalg.solve(h+.1*np.eye(x.shape[1]),b)
    return np.clip(q[score]+.5*((x[score]-center)/scale@fit),0,1)


def check_arms():
    a=np.array([5.,1.,1.,3.])
    np.testing.assert_array_equal(rank(a),[.875,.25,.25,.625])
    np.testing.assert_array_equal(rank(a),rank(100*a))
    x=np.random.default_rng(42).normal(size=(200,3))
    y=np.arange(200)%3==0
    q=np.full(200,.5)
    ampl=np.abs(x[:,0])
    tr=np.arange(200)<160
    xs={k:weights(x,q,tr,~tr,y,ampl,k) for k in ("bulktail","inverse","ordinary")}
    np.testing.assert_array_equal(xs["ordinary"],overlay(x,q,tr,~tr,q>0,y))
    assert not np.array_equal(xs["ordinary"],xs["bulktail"])
    ampl[~tr]=np.nan
    y[~tr]=~y[~tr]
    for k,out in xs.items():
        np.testing.assert_array_equal(out,weights(x,q,tr,~tr,y,ampl,k))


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
    out["paired_month"]={k:dict(delta=score["bulktail"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["bulktail"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["bulktail"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    fields=np.column_stack([stored[k]-p_all for k in ("additive","daily","compass")])
    eligible=np.isfinite(fields).all(1)
    x=np.clip(10*fields,-1,1)
    ts,p,_=read("H1",folder)
    close_at,path=daily(ts,p)
    i=np.searchsorted(close_at,when)
    assert np.all(close_at[i]==when) and np.all(close_at[i-1]==when-DAY)
    ret=np.log(path[i,-1]/path[i-1,-1])
    np.testing.assert_array_equal(ret>0,full_y)
    ampl=np.abs(np.round(ret,12))
    names=("bulktail","inverse","ordinary")
    adjust=np.zeros(len(when),dtype=bool)
    all_preds={k:[] for k in ("constant","additive",*names)}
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
        assert eligible.all()
        for k in names:
            pp[k]=weights(x,base,train,score,full_y,ampl,k)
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
    for k in names:
        np.testing.assert_array_equal(pp[k][~adjust],pp["additive"][~adjust])
    usable={k:v for k,v in folds.items() if v["matched_training_n"]>=90 and v["matched_test_n"]>0}
    wins={k:sum(f["scores"]["bulktail"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["bulktail"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
