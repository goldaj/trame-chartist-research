"""ENVELOPE: geometry of observed hourly candle bounds inside the daily token."""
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
from research.s3r_exotic.terrace import ranges

PROTOCOL="ad317ded093d20cadec7386601cc8056e6f1d9c0"
CONTROLS=("additive","center","mirror")


def mark(p,lo,hi):
    width=hi-lo
    a=np.divide(2.*p-hi-lo,width,out=np.zeros_like(p),where=width>0).mean(1)
    l=lo.min(1);h=hi.max(1)
    b=np.divide(2.*p[:,-1]-h-l,h-l,out=np.zeros(len(l)),where=h>l)
    return np.c_[a,b]


def window(c,low,high,w):
    p,lo,hi=[x[:,-w:] for x in (c,low,high)]
    ok=(np.isfinite(p)&np.isfinite(lo)&np.isfinite(hi)&(lo>0)&(lo<=p)&(p<=hi)).all(1)
    p,lo,hi=[np.log(np.where(ok[:,None],v,1.)) for v in (p,lo,hi)]
    width=(hi-lo)/2
    return {"envelope":mark(p,lo,hi),"center":mark(p,p-width,p+width),"mirror":mark(p,2*p-hi,2*p-lo)}


def encode(t,path,ix,vol,lo,hi):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    a,b=[window(path[ix],lo[ix],hi[ix],w) for w in (6,24)]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        **{k:np.c_[add,a[k],b[k]] for k in a},"lean":np.c_[add,a["envelope"]]}


def check():
    base_twin.check()
    p=np.array([[2.,2.,3.]])
    l=p-1.
    h=p+4.
    a=window(p,l,h,3)
    np.testing.assert_allclose(a["envelope"][:,0],-a["mirror"][:,0],atol=1e-14)
    np.testing.assert_allclose(a["center"][:,0],0.,atol=1e-14)
    for k,b in window(p*9,l*9,h*9,3).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)
    assert all(not x.any() for x in window(0*p+1.,0*p+1.,0*p+1.,3).values())
    assert all(not x.any() for x in window(p,-l,h,3).values())
    r=np.r_[p,p*50].reshape(2,3)
    l0=np.r_[l,l*50].reshape(2,3)
    h0=np.r_[h,h*50].reshape(2,3)
    for k,b in window(r,l0,h0,3).items():
        np.testing.assert_array_equal(a[k][0],b[0])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["envelope"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["envelope"]-boot[k],.05/3)))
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
    low,high=ranges(folder,ts)
    lt,lo=daily(ts,low)
    ht,hi=daily(ts,high)
    np.testing.assert_array_equal(t,lt)
    np.testing.assert_array_equal(t,ht)
    inp=encode(t,paths,ix,volume,lo,hi)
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
    wins={k:sum(f["scores"]["envelope"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
