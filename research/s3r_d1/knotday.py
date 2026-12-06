"""KNOTDAY: stacked ordinal closures in completed UTC days."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as original_twin

from research.s3r_exotic.knotword import shape

PROTOCOL="0e46538916ea931b1240cb2f3dad5a86d7f6ac91"
CONTROLS=("additive","net","queue","shuffled")
PERM=np.random.default_rng(20261206).permutation(12)


def pairs(path,i):
    q=np.c_[path[i-1,-1],path[i,1::2]]
    return np.log(q[:,1:]/q[:,:-1])


def alphabet(path,i):
    ref=i[:,None]-np.arange(1,6)
    historic=pairs(path,ref.ravel()).reshape(len(i),60)
    scale=np.maximum(1e-8,np.median(np.abs(historic),axis=1))
    r=pairs(path,i)
    return (np.sign(r)*(1+(np.abs(r)>scale[:,None]))).astype(np.int8)


def encode(t,path,i,vol):
    src=original_twin.encode(t,path,i,vol)
    q=alphabet(path,i)
    add=src["additive"]
    base=np.c_[add,q.sum(1)/24.,(np.abs(q)==2).mean(1)]
    f=shape(q)
    return {"daily":src["daily"],"compass":src["compass"],"additive":add,
            "net":base,"knotday":np.c_[base,f],"shuffled":np.c_[base,shape(q[:,PERM])],
            "queue":np.c_[base,shape(q,True)],"lean":np.c_[base,f[:,1]]}


def check():
    original_twin.check()
    q=np.array([[2,1,-2,-1]])
    np.testing.assert_array_equal(shape(q),0.)
    np.testing.assert_array_equal(shape(q,True),[[.5,.25,-.25]])
    trace=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=(1.+np.cos(np.arange(26*24)*.19)).reshape(26,24)
    t=np.arange(1,27)*DAY
    ix=np.array([22])
    np.testing.assert_allclose(pairs(trace,ix).sum(1),np.log(trace[ix,-1]/trace[ix-1,-1]),atol=1e-12)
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["knotday"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["knotday"]-boot[k],.05/4)))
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
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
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
    wins={k:sum(f["scores"]["knotday"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
