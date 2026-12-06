"""STRATUM: causal relative ranks of closed-day quantities."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

PROTOCOL="d79457d4786b15941db1a89763323d61c3e74e4a"
CONTROLS=("compass","median","raw")


def day(path,i):
    c=np.c_[path[i-1,-1],path[i]]
    r=np.log(c[:,1:]/c[:,:-1])
    s=(r*r).sum(1)
    h=np.log(path[i].max(1)/path[i].min(1))
    return np.c_[r.sum(1),np.abs(r).sum(1),h,(np.sign(r)*r*r).sum(1)/np.where(s>0,s,1.)]


def compare(q, hist):
    assert q.shape[0]==hist.shape[0]
    ranks=np.sign(q[:,None,:]-hist).mean(1)
    center=np.median(hist,axis=1)
    dev=np.median(np.abs(hist-center[:,None,:]),axis=1)
    relative=np.clip((q-center)/np.maximum(dev,1e-8),-8.,8.)
    return ranks,relative


def encode(t,path,i):
    src=original(t,path,i)
    assert np.min(i)>=20
    old=i[:,None]-np.arange(1,20)[None,:]
    q=day(path,i)
    hist=day(path,old.ravel()).reshape(len(i),19,4)
    f,m=compare(q,hist)
    base=src["compass"]
    return {"daily":src["daily"],"compass":base,"stratum":np.c_[base,f],
            "median":np.c_[base,m],"raw":np.c_[base,q],"lean":np.c_[base,f[:,:2]]}


def check():
    check_base()
    r,m=compare(np.array([[2.,2.,0.,0.]]),np.array([[[1.,2.,0.,0.],[2.,2.,0.,0.],[3.,1.,0.,0.]]]))
    np.testing.assert_array_equal(r,[[0.,1/3,0.,0.]])
    np.testing.assert_array_equal(m,0.)
    np.testing.assert_array_equal(day(np.ones((22,24)),np.array([20])),0.)
    trace=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    t=np.arange(1,27)*DAY
    ix=np.array([22])
    a=encode(t,trace,ix)
    future=trace.copy()
    future[23:]*=45.
    for sample in (future,trace*100):
        b=encode(t,sample,ix)
        for k in a:
            np.testing.assert_allclose(a[k],b[k],atol=1e-12)
    z=trace.copy();z[22]*=3.
    np.testing.assert_array_equal(day(trace,np.arange(3,22)),day(z,np.arange(3,22)))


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["stratum"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["stratum"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    t,paths=daily(*read("H1",folder)[:2])
    ix=cohort(t)
    y=paths[ix+1,-1]>paths[ix,-1]
    when=t[ix+1]
    inp=encode(t,paths,ix)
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
    wins={k:sum(f["scores"]["stratum"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
          for k in CONTROLS}
    joined["years_positive"]=wins
    joined["passes"]=bool(min(wins.values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values()))
    proof={"t":when,"y":y,"prior":p0,**pp}
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode());h.update(v.tobytes())
    metrics=dict(protocol=PROTOCOL,source_sha256=SOURCE,numpy=np.__version__,folds=folds,pooled=joined,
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
