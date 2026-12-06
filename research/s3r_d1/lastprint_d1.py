"""LASTPRINT D1: smooth one terminal price without modifying the target."""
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

PROTOCOL="8c7209cada9bffcee8396002120f3d82851acdc4"
CONTROLS=("additive","median3","laggap")


def features(path,ix,base,w):
    p=path[ix].copy()
    anchor=path[ix-1,-1]
    c=path[:,-1]
    term=np.median(p[:,-w:],axis=1)
    ret=np.diff(np.log(np.c_[anchor,p]),axis=1)
    den=np.maximum(.25e-4,np.abs(ret).sum(1))
    deviation=np.log(p[:,-1]/term)/den
    lagged=np.log(p[:,-w-1]/np.median(p[:,-2*w:-w],axis=1))/den
    p[:,-1]=term
    rank=np.column_stack([.5*np.sign(term[:,None]-c[ix[:,None]-np.arange(1,z+1)]).mean(1)
                          for z in (1,5,10,20)])
    intra=np.column_stack([.5*np.sign(p[:,-1:]-p[:,-z-1:-1]).mean(1) for z in (3,6,12,23)])
    q=np.c_[anchor,p]
    returns=np.log(q[:,1:]/q[:,:-1])
    breadth=np.abs(returns).sum(1)
    past,_=base_twin.price_metrics(path,(ix[:,None]-np.arange(1,6)).ravel())
    u=base_twin.diff_rank(breadth,past.reshape(len(ix),5))
    net=returns.sum(1)/np.where(breadth>0,breadth,1.)
    return np.c_[rank,base[:,4:6],intra,u,net,base[:,-2:]],deviation,lagged


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    a,d,b=features(path,ix,add,3)
    v=features(path,ix,add,6)[0]
    return {k:data[k] for k in ("daily","compass","additive")}|{
        "median3":a,"median6":v,"lastprint":np.c_[a,d],"laggap":np.c_[a,b]}


def check():
    base_twin.check()
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    ix=np.array([22])
    a=encode(t,p,ix,vol)
    full=base_twin.encode(t,p,ix,vol)["additive"]
    np.testing.assert_array_equal(features(p,ix,full,1)[0],full)
    z=p*23.;z[23:]*=30.
    for k,b in encode(t,z,ix,vol*9).items():
        np.testing.assert_allclose(a[k],b,atol=1e-12)
    dates=t[np.arange(26)!=21]
    assert len(cohort(dates))==0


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["lastprint"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["lastprint"]-boot[k],.05/3)))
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
    with np.load(Path("daily40/private_predictions.npz"),allow_pickle=False) as r:
        for a,b in ((when,r["t"]),(y,r["y"]),(p0,r["prior"]),(pp["additive"],r["additive"])):
            np.testing.assert_array_equal(a,b)
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["lastprint"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
