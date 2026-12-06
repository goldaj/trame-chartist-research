"""COUPLING: aligned intraday signed returns and volume shares."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

PROTOCOL="5fb91f85fd00bcbee7fa8e4ff65c4247674092fc"
CONTROLS=("price","margins","rotation","shuffled")
PERM=np.random.default_rng(20261206).permutation(24)


def shares(v):
    ok=np.isfinite(v).all(1)&(v>=0.).all(1)&(v.sum(1)>0.)
    q=np.where(ok[:,None],v,0.)
    s=q.sum(1,keepdims=True)
    return q/np.where(s>0.,s,1.),ok


def shape(r,v,ok):
    w=v-1/24.
    return np.where(ok[:,None],np.c_[(r*w).sum(1),(r[:,-6:]*w[:,-6:]).sum(1),
                      (np.abs(r)*w).sum(1),(np.abs(r[:,-6:])*w[:,-6:]).sum(1)],0.)


def encode(t,path,i,vol):
    src=original(t,path,i)
    c=np.c_[path[i-1,-1],path[i]]
    r=np.log(c[:,1:]/c[:,:-1])
    d=np.abs(r).sum(1,keepdims=True)
    rr=r/np.where(d>0,d,1.)
    p=np.c_[src["compass"],rr.sum(1),(rr*rr).sum(1)]
    v,ok=shares(vol[i])
    base=np.c_[p,(v*v).sum(1),v[:,-6:].sum(1),ok]
    q=shape(rr,v,ok)
    return {"daily":src["daily"],"compass":src["compass"],"price":p,"margins":base,
            "coupling":np.c_[base,q],"rotation":np.c_[base,shape(rr,np.roll(v,6,axis=1),ok)],
            "shuffled":np.c_[base,shape(rr,v[:,PERM],ok)],"lean":np.c_[base,q[:,0]]}


def check():
    check_base()
    r=np.r_[np.zeros(23),-1.][None,:]
    q,ok=shares(np.ones((1,24)))
    np.testing.assert_array_equal(shape(r,q,ok),0.)
    q,ok=shares(np.r_[np.zeros(23),8.][None,:])
    np.testing.assert_allclose(shape(r,q,ok),[[-23/24,-23/24,23/24,23/24]])
    q,ok=shares(np.tile(np.array([[np.nan]]),(1,24)))
    np.testing.assert_array_equal(shape(r,q,ok),0.)
    trace=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=(1.+np.cos(np.arange(26*24)*.19)).reshape(26,24)
    t=np.arange(1,27)*DAY
    ix=np.array([22])
    a=encode(t,trace,ix,vol)
    future=trace.copy()
    future[23:]*=45.
    vol_future=vol.copy();vol_future[23:]*=30.
    for sample,v in ((future,vol_future),(trace*100,vol*500)):
        b=encode(t,sample,ix,v)
        for k in a:
            np.testing.assert_allclose(a[k],b[k],atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["coupling"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["coupling"]-boot[k],.05/4)))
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
    inp=encode(t,paths,ix,volume)
    availability=int(inp["margins"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp)}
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
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["coupling"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
