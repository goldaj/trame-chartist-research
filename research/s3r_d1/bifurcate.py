"""BIFURCATE-D1: pooled-covariance prototype mixtures conditioned on outcome size."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

PROTOCOL="0b8e68da918d596f420deed3e88110ce80a2e94b"
CONTROLS=("additive","turned","linear")


def glyph(train,classes,score,n):
    mean=train.mean(0)
    scale=np.maximum(1.,train.std(0))
    a=(train-mean)/scale
    b=(score-mean)/scale
    variance=np.maximum(.01,a.var(0))
    count=np.bincount(classes,minlength=n)
    centers=np.array([a[classes==k].mean(0) if count[k] else np.zeros(a.shape[1]) for k in range(n)])
    lp=-.5*np.square(b[:,None,:]-centers[None,:,:]).__truediv__(variance).sum(2)+np.log1p(count)
    q=np.exp(lp-lp.max(1,keepdims=True))
    return q/q.sum(1,keepdims=True)


def decode(x,y,large,train,score):
    xx=x[train]
    yy=y[train]
    ll=large[train].copy()
    shuffled=ll.copy()
    rng=np.random.default_rng(20261206)
    for k in (False,True):
        shuffled[yy==k]=rng.permutation(ll[yy==k])
    return {"bifurcate":glyph(xx,2*yy+ll,x[score],4)[:,2:].sum(1),
            "turned":glyph(xx,2*yy+shuffled,x[score],4)[:,2:].sum(1),
            "linear":glyph(xx,yy.astype(int),x[score],2)[:,1]}


def check():
    base_twin.check()
    x=np.array([[-2.],[-.2],[.2],[2.]])
    test=x.copy()
    p=glyph(x,np.array([3,0,1,2]),test,4)[:,2:].sum(1)
    assert p[0]>.5 and p[-1]>.5 and (p[1:3]<.5).all()
    np.testing.assert_array_equal(glyph(x,np.array([1,0,0,1]),test,2)[:,1],.5)
    y=np.array([1,0,0,1,1,0],bool); l=np.array([1,0,1,0,0,1],bool)
    z=np.r_[x,[[1.],[2.]]]
    ix=np.arange(len(y))<4
    a=decode(z,y,l,ix,~ix)
    y[~ix]=~y[~ix];l[~ix]=~l[~ix]
    for k,b in decode(z,y,l,ix,~ix).items():
        np.testing.assert_array_equal(a[k],b)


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
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["bifurcate"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["bifurcate"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,v=read("H1",folder)
    t,paths=daily(ts,p)
    vt,volume=daily(ts,v)
    np.testing.assert_array_equal(t,vt)
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp=base_twin.encode(t,paths,ix,volume)
    daily_log=np.log(paths[:,-1])
    r=np.diff(daily_log[ix[:,None]+np.arange(-20,1)],axis=1)
    large=np.abs(daily_log[ix+1]-daily_log[ix])>np.median(np.abs(r),axis=1)
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"bifurcate","turned","linear")}
    all_t=[];all_y=[];all_prior=[];folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=when<a-20*DAY
        score=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[score].min() and when[score].max()<END
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for k,f in inp.items():
            pp[k]=ridge(f[train],f[score],y[train])
        pp.update(decode(inp["additive"],y,large,train,score))
        # Each annual score is descriptive; only the pooled comparison bootstraps.
        folds[str(year)]={"n":int(score.sum()),"train_n":int(train.sum()),"prior":prior,
            "last_training_label":int(when[train].max()),
            "scores":{k:dict(ba=float(ba(confusion(y[score],p,prior).sum(0))),brier=float(np.mean((p-y[score])**2)))
                      for k,p in pp.items()}}
        all_t.append(when[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
        for k,p in pp.items():
            all_preds[k].append(p)
    when,y,p0=map(np.concatenate,(all_t,all_y,all_prior))
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    assert len(when)==1826
    from research.s3r_d1.anchormark_d1 import record
    frozen,_=record(Path("."),38)
    for k,v in (("t",when),("y",y),("prior",p0),("additive",pp["additive"])):
        np.testing.assert_array_equal(v,frozen[k])
    joined=report(when,y,p0,pp)
    joined["flips"]={k:int(np.count_nonzero((v>p0)!=(pp["additive"]>p0))) for k,v in pp.items()}
    wins={k:sum(f["scores"]["bifurcate"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,available=availability,folds=folds,pooled=joined,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 predictions_content_sha256=h.hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    print(json.dumps(joined,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.data,cli.out)
