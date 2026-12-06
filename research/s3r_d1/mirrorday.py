"""MIRRORDAY: direction decoding equivariant to reflection in log-price."""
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

PROTOCOL="94f1058448c7adb5d971bcd0c320f4c642390a3f"
CONTROLS=("additive","free","unsigned")


ODD=[0,1,2,3,6,7,8,9,11]
EVEN=[4,5,10,12,13]


def enrich(base):
    assert base.shape[1]==14
    odd=base[:,ODD]
    inv=base[:,EVEN]
    return np.c_[odd,(odd[:,:,None]*inv[:,None,:]).reshape(len(base),-1)],inv


def predict(a,b,y,prior):
    norm=np.maximum(1.,a.std(0))
    x=a/norm
    z=b/norm
    w=np.linalg.solve(x.T@x/len(y)+.1*np.eye(x.shape[1]),x.T@(y-prior)/len(y))
    bound=min(prior,1.-prior)
    return prior+np.clip(z@w,-bound,bound)


def mirror(x,y,train,score,prior):
    p,q=enrich(x)
    a=np.c_[p,q]
    return {"mirrorday":predict(p[train],p[score],y[train],prior),
            "free":ridge(a[train],a[score],y[train]),
            "unsigned":predict(np.abs(p[train]),np.abs(p[score]),y[train],prior),
            "lean":predict(p[train,:9],p[score,:9],y[train],prior)}


def check():
    base_twin.check()
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    v=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    t=np.arange(26)*DAY
    ix=np.array([21,22,23])
    a,b=enrich(base_twin.encode(t,p,ix,v)["additive"])
    u,w=enrich(base_twin.encode(t,1/p,ix,v)["additive"])
    np.testing.assert_allclose(a,-u,atol=1e-12)
    np.testing.assert_allclose(b,w,atol=1e-12)
    z=p.copy()
    z[24:]*=30.
    g,_=enrich(base_twin.encode(t,z,ix,v)["additive"])
    np.testing.assert_array_equal(a,g)
    y=np.array([True,False,True])
    prior=.3
    np.testing.assert_allclose(predict(a,a,y,prior)+predict(a,-a,y,prior),2*prior)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["mirrorday"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["mirrorday"]-boot[k],.05/3)))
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
    data=base_twin.encode(t,paths,ix,volume)
    inp={k:data[k] for k in ("daily","compass","additive")}
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"mirrorday","free","unsigned","lean")}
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
        pp.update(mirror(inp["additive"],y,train,score,prior))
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
    wins={k:sum(f["scores"]["mirrorday"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
