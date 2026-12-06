"""STREAK: directional episodes in the closed UTC day."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

PROTOCOL="0af961a8af41a48ef0d3787eaafac453cc74a186"
CONTROLS=("additive","lean","shuffled")
PERM=np.r_[np.random.default_rng(20261206).permutation(23),23]


def shape(r):
    s=np.sign(r)
    n,w=s.shape
    counts=np.zeros(n,dtype=int)
    high=np.zeros(n,dtype=int)
    low=np.zeros(n,dtype=int)
    for j in range(w):
        counts=np.where((s[:,j]==s[:,j-1]) if j else False,counts+1,1)
        high=np.maximum(high,np.where(s[:,j]==1,counts,0))
        low=np.maximum(low,np.where(s[:,j]==-1,counts,0))
    remaining=np.arange(w)[None,:]>=w-counts[:,None]
    return np.c_[high/w,low/w,(s[:,:-1]*s[:,1:]==-1).mean(1),s[:,-1]*counts/w,
                 (r*remaining).sum(1)]


def encode(t,path,i):
    src=original(t,path,i)
    c=np.c_[path[i-1,-1],path[i]]
    r=np.log(c[:,1:]/c[:,:-1])
    w=np.abs(r).sum(1,keepdims=True)
    rr=r/np.where(w>0,w,1.)
    base=np.c_[src["compass"],rr.sum(1),(rr>0).mean(1),(rr<0).mean(1)]
    f=shape(rr)
    return {"daily":src["daily"],"compass":src["compass"],"additive":base,
            "streak":np.c_[base,f],"shuffled":np.c_[base,shape(rr[:,PERM])],
            "lean":np.c_[base,f[:,4]]}


def check():
    check_base()
    r=np.array([[1.,1.,0.,-1.,1.,-2.,-3.]])/9.
    np.testing.assert_allclose(shape(r),[[2/7,2/7,2/6,-2/7,-5/9]])
    np.testing.assert_array_equal(shape(np.zeros((1,24))),0.)
    r=np.arange(24)
    np.testing.assert_array_equal(np.sort(r[PERM]),r)
    assert r[PERM][-1]==r[-1]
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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["streak"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["streak"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["streak"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
