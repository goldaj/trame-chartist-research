"""DENSITY: fee concentration on filled-block days."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import daily,DAY,END


from research.s3r_d1.anchormark_d1 import record
from research.s3r_d1.blockclock import native

PROTOCOL="03db4797949c6b7a68e3bbcc6227fc18dde41beb"
CONTROLS=("additive","totals","rotated")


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


def glyph(hi,fees,sign):
    tot=fees.sum(1)
    q=np.divide((hi*fees).sum(1),tot,out=np.zeros_like(tot),where=tot>0.)
    return np.c_[hi.mean(1),q,hi[:,7:].mean(1)-hi[:,:7].mean(1),(hi*sign).mean(1)]


def arms(origins,net,close):
    want=origins[:,None]-np.arange(17,2,-1)*DAY
    p=np.array([[close.get(t,np.nan) for t in row] for row in want])
    x=np.array([[net.get(t,np.full(3,np.nan)) for t in row[1:]] for row in want])
    ok=np.isfinite(x).all((1,2))&np.isfinite(p).all(1)&(p>0.).all(1)
    blk,dense,fees=x.transpose(2,0,1)
    cnt=np.round(blk*dense,7)
    d=np.round(dense,9)
    hi=d>np.median(d,axis=1,keepdims=True)
    total=cnt>np.median(cnt,axis=1,keepdims=True)
    sign=np.sign(np.round(np.diff(np.log(np.where(ok[:,None],p,1.)),axis=1),12))
    out={"density":glyph(hi,fees,sign),"totals":glyph(total,fees,sign),
         "rotated":glyph(np.roll(hi,7,axis=1),fees,sign)}
    return {k:np.where(ok[:,None],v,np.nan) for k,v in out.items()},ok


def check_arms():
    t=200*DAY
    y={t-j*DAY:np.exp(-.01*j) for j in range(50)}
    x={t-j*DAY:np.array([10.+j%2,100/(10.+j%2),1.+j%2]) for j in range(50)}
    f,use=arms(np.array([t]),x,y)
    assert use[0]
    np.testing.assert_array_equal(f["density"],[[.5,1/3,-1/7,.5]])
    assert not f["totals"].any()
    assert f["rotated"][0,1]>f["density"][0,1]
    x={k:v*np.array([3.,10.,5.]) for k,v in x.items()}
    x[t-2*DAY]=np.array([10.,1e12,.001]);y[t]=1e12
    g,use=arms(np.array([t]),x,{k:v*56 for k,v in y.items()})
    assert use[0]
    for k in f:
        np.testing.assert_array_equal(f[k],g[k])
    del x[t-16*DAY]
    assert not arms(np.array([t]),x,y)[1].any()
    assert glyph(np.ones((1,14),dtype=bool),np.zeros((1,14)),np.zeros((1,14)))[0,1]==0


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
    out["paired_month"]={k:dict(delta=score["density"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["density"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["density"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,private,root):
    check()
    check_arms()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    date,path=daily(ts,p)
    spot=dict(zip(date,path[:,-1]))
    hashes,tape=native(private,False)
    assert hashes["sha256"]=="d0f9aee7dd93223712a6800768f82b4eed24b716adcce0ac00421b47f4742d43"
    stored,orig_hash=record(root,38)
    when,full_y,p_all,base=(stored[k] for k in ("t","y","prior","additive"))
    assert len(when)==1826 and when.max()<END
    inp,eligible=arms(when-DAY,tape,spot)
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
    wins={k:sum(f["scores"]["density"]["ba"]>f["scores"][k]["ba"]
                for f in usable.values()) for k in CONTROLS}
    joined["usable_months"]=len(usable)
    joined["months_positive"]=wins
    joined["decisions_changed"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    ch=(pp["density"]>p0)!=(pp["additive"]>p0)
    joined["absolute_delta_bound"]=float(.5*(ch[y].mean()+ch[~y].mean()))
    joined["passes"]=bool(usable and min(wins.values())/len(usable)>=.8 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,"adjustable":adjust,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,sources=hashes,upstream_content_sha256=orig_hash,folds=folds,pooled=joined,adjustable=focused,n_eligible=int(eligible.sum()),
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
