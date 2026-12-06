"""BEACON: a projected multi-day center versus a static anchor."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

PROTOCOL="5e6280d902895d1f7566d2c55385f9e571539fce"
CONTROLS=("compass","horizontal","delayed")
STEPS=np.arange(1,25)/24.


def context(path,i):
    history=np.log(path[i[:,None]-np.arange(6,0,-1)])
    m=np.median(history,axis=2)
    width=np.maximum(1e-8,np.median(np.ptp(history,axis=2)*.5,axis=1))
    return m[:,5],(m[:,5]-m[:,3])*.5,(m[:,2]-m[:,0])*.5,width


def shape(path, anchor, slope, width):
    z=(path-anchor[:,None]-slope[:,None]*STEPS)/width[:,None]
    above=z>1.
    below=z< -1.
    out=above|below
    return np.c_[np.clip(z[:,-1],-8.,8.),above.mean(1),below.mean(1),
                 (out[:,:-1]&~out[:,1:]).mean(1)]


def encode(t,path,i):
    src=original(t,path,i)
    a,s,old,w=context(path,i)
    p=np.log(path[i])
    f=shape(p,a,s,w)
    base=src["compass"]
    return {"daily":src["daily"],"compass":base,"beacon":np.c_[base,f],
            "horizontal":np.c_[base,shape(p,a,np.zeros_like(s),w)],
            "delayed":np.c_[base,shape(p,a,old,w)],"lean":np.c_[base,f[:,0]]}


def check():
    check_base()
    a=np.array([1.])
    slope=np.array([.75])
    w=np.array([.2])
    p=a[:,None]+slope[:,None]*STEPS
    np.testing.assert_allclose(shape(p,a,slope,w),0.,atol=1e-14)
    z=p.copy();z[0,21]+=.4
    np.testing.assert_allclose(shape(z,a,slope,w),[[0.,1/24,0.,1/23]],atol=1e-14)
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
    z=trace.copy()
    z[22]*=30.
    np.testing.assert_array_equal(context(z,ix),context(trace,ix))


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["beacon"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["beacon"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["beacon"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
