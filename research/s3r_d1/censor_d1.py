"""CENSOR D1: mask the end of day while keeping the original forecast target."""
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

PROTOCOL="186b9d150af18a05c13e0e20b4f6825f2fcfce24"
CONTROLS=("hours1","hours3","hours6")


def features(path,ix,vol,base,n):
    vis=path[ix,:24-n]
    term=vis[:,-1]
    cur=np.c_[vis,np.repeat(term[:,None],n,axis=1)]
    c=path[:,-1]
    ranks=np.column_stack([.5*np.sign(term[:,None]-c[ix[:,None]-np.arange(1,w+1)]).mean(1)
                          for w in (1,5,10,20)])
    intra=np.column_stack([.5*np.sign(cur[:,-1:]-cur[:,-w-1:-1]).mean(1)
                          for w in (3,6,12,23)])
    r=np.diff(np.log(np.c_[c[ix-1],cur]),axis=1)
    breadth=np.abs(r).sum(1)
    past,_=base_twin.price_metrics(path,(ix[:,None]-np.arange(1,6)).ravel())
    u=base_twin.diff_rank(breadth,past.reshape(len(ix),5))
    net=r.sum(1)/np.where(breadth>0,breadth,1.)
    vv,ok=base_twin.vrank(vol[:,:24-n],ix)
    partial=np.c_[ranks,base[:,4:6],intra,u,net,vv,ok]
    return partial


def encode(t,path,ix,vol):
    data=base_twin.encode(t,path,ix,vol)
    add=data["additive"]
    arms={f"hours{n}":features(path,ix,vol,add,n) for n in (1,3,6)}
    three=arms["hours3"]
    return {k:data[k] for k in ("daily","compass","additive")}|arms|{
        "only_price":np.c_[three[:,:-2],add[:,-2:]],
        "only_volume":np.c_[add[:,:-2],three[:,-2:]]}


def check():
    base_twin.check()
    t=np.arange(26)*DAY
    p=100*np.exp(np.cumsum(np.sin(np.arange(26*24)*.22)*.01)).reshape(26,24)
    vol=3.+np.cos(np.arange(26*24)*.19).reshape(26,24)
    i=np.array([22])
    a=encode(t,p,i,vol)
    z=p.copy();v=vol.copy()
    z[22,-1]*=15.
    v[22,-1]*=40.
    b=encode(t,z,i,v)
    for k in ("hours1","hours3","hours6"):
        np.testing.assert_array_equal(a[k],b[k])
    assert not np.array_equal(a["additive"],b["additive"])
    for k,v in encode(t,p*7,i,vol*9).items():
        np.testing.assert_allclose(a[k],v,atol=1e-12)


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["additive"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["additive"]-boot[k],.05/3)))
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
    with np.load(Path("daily38/private_predictions.npz"),allow_pickle=False) as r:
        for a,b in ((when,r["t"]),(y,r["y"]),(p0,r["prior"]),(pp["additive"],r["additive"])):
            np.testing.assert_array_equal(a,b)
    joined=report(when,y,p0,pp)
    wins={k:sum(f["scores"]["additive"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
