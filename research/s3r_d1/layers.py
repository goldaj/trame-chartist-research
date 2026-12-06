"""LAYERS: multi-month price levels and percentile context."""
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

PROTOCOL="970c16eb147f81d69cf9209e749a26d22fdd5068"
CONTROLS=("additive","delay","short")


def position(t,logp,ix,w,delayed=0):
    expected=t[ix,None]-DAY*(delayed+np.arange(1,w+1))
    j=np.minimum(np.searchsorted(t,expected),len(t)-1)
    available=t[j]==expected
    n=available.sum(1)
    v=logp[j]
    cur=logp[ix]
    lo=np.where(available,v,np.inf).min(1)
    hi=np.where(available,v,-np.inf).max(1)
    lo=np.where(n>0,lo,0.)
    hi=np.where(n>0,hi,0.)
    rank=np.where(available,np.sign(cur[:,None]-v),0.).sum(1)/np.maximum(n,1.)
    span=hi-lo
    rel=np.divide(2.*cur-hi-lo,span,out=np.zeros(len(span)),where=span>0)
    return np.where((n>=np.ceil(.8*w))[:,None],np.c_[rank,np.clip(rel,-1.,1.)],0.)


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    logp=np.log(path[:,-1])
    add=data["additive"]
    def branch(widths,lag=0):
        return np.concatenate([position(t,logp,ix,w,lag) for w in widths],axis=1)
    return {k:data[k] for k in ("daily","compass","additive")}|{
        "layers":np.c_[add,branch((60,120,240))],
        "delay":np.c_[add,branch((60,120,240),30)],
        "short":np.c_[add,branch((6,12,24))],
        "lean":np.c_[add,branch((120,))]}


def check():
    base_twin.check()
    t=np.arange(360)*DAY
    p=np.arange(360,dtype=float)
    i=np.array([300])
    np.testing.assert_array_equal(position(t,p,i,240),[[1.,1.]])
    np.testing.assert_array_equal(position(t,0*p,i,240),[[0.,0.]])
    keep=(t//DAY<=100)|(t//DAY>=300)
    np.testing.assert_array_equal(position(t[keep],p[keep],np.array([101]),240),[[0.,0.]])
    pp=np.sin(p)
    a=position(t,pp,i,240)
    np.testing.assert_allclose(position(t,pp+12,i,240),a)
    pp[301:]+=70
    np.testing.assert_array_equal(position(t,pp,i,240),a)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["layers"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["layers"]-boot[k],.05/3)))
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
    wins={k:sum(f["scores"]["layers"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
