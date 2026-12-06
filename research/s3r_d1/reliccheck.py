"""RELICCHECK: non-affine controls for the age of extremes."""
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
from research.s3r_d1.relic import ages, features as old_features, check as relic_check
from research.s3r_exotic.cut import splitmix

PROTOCOL="74853cda064595bc7c802ea2f5e4b5c8d964d1d7"
CONTROLS=("additive","perm","roll")


def views(a,t):
    w=a.shape[1]
    order=np.r_[0,1+np.random.default_rng(20261206).permutation(w-1)]
    shift=1+(splitmix(t)%(w-2)).astype(int)
    idx=1+(np.arange(w-1)[None,:]+shift[:,None])%(w-1)
    return a[:,order],np.c_[a[:,0],np.take_along_axis(a,idx,axis=1)]


def features(t,p,ix,w):
    expected=t[ix,None]-DAY*np.arange(w)
    j=np.minimum(np.searchsorted(t,expected),len(t)-1)
    ok=np.all(t[j]==expected,axis=1)
    a=p[j]
    b,c=views(a,t[ix])
    return {k:np.where(ok[:,None],ages(q),0.) for k,q in
            {"relic":a,"perm":b,"roll":c}.items()}


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    logp=np.log(path[:,-1])
    add=data["additive"]
    a,b=[features(t,logp,ix,w) for w in (30,90)]
    aa,bb=[old_features(t,logp,ix,w)["level"] for w in (30,90)]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        **{k:np.c_[add,a[k],b[k]] for k in a},"level":np.c_[add,aa,bb]}


def check():
    relic_check()
    a=np.tile(np.arange(30,dtype=float),(20,1))
    t=np.arange(20)*DAY
    p,q=views(a,t)
    for x in (p,q):
        np.testing.assert_array_equal(x[:,0],a[:,0])
        np.testing.assert_array_equal(np.sort(x,axis=1),a)
        assert not np.array_equal(x,a)
    assert np.unique(q[:,1]).size>1
    assert np.unique(np.diff(p[0,1:])).size>1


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["relic"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["relic"]-boot[k],.05/3)))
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
    with np.load(Path("daily35/private_predictions.npz"),allow_pickle=False) as r:
        for a,b in ((when,r["t"]),(y,r["y"]),(p0,r["prior"]),(pp["relic"],r["relic"]),(pp["additive"],r["additive"])):
            np.testing.assert_array_equal(a,b)
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["relic"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
