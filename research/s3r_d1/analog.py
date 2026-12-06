"""ANALOG: continuous curve retrieval with historical-only labels."""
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

PROTOCOL="adc9bd54ee6c3eb28b59c64de35a57239de729d6"
CONTROLS=("additive","sorted","shift")


def shapes(r):
    den=np.abs(r).sum(1)
    z=r/np.where(den>0,den,1.)[:,None]
    def path(v):
        return (np.cumsum(v,axis=1)-v.sum(1,keepdims=True)*np.arange(1,25)/24.)[:,1:-1:2]
    return path(z),path(np.sort(z,axis=1))


def near(a,b):
    d=np.sum((a[:,None,:]-b[None,:,:])**2,axis=2)
    return np.argsort(d,axis=0,kind="stable")[:128]


def analog(f,g,y,train,score,ridge_p):
    n=near(f[train],f[score])
    ng=near(g[train],g[score])
    label=y[train]
    vote=lambda x,k: label[x[:k]].mean(0)
    return {**{name:.5*(ridge_p+v) for name,v in
               {"analog":vote(n,32),"lean":vote(n,8),"rich":vote(n,128),
                "sorted":vote(ng,32),"shift":np.roll(label,31)[n[:32]].mean(0)}.items()},
            "direct":vote(n,32)}


def check():
    base_twin.check()
    u=np.zeros((3,24))
    u[0,0]=1
    u[1,-1]=1
    a,b=shapes(u)
    assert a.shape==(3,11)
    assert (a[0]>0).all() and (a[1]<0).all()
    np.testing.assert_array_equal(b[0],b[1])
    np.testing.assert_array_equal(shapes(u*23.)[0],a)
    np.testing.assert_array_equal(near(np.array([[0.],[0.],[1.]]),np.array([[0.]])).ravel(),[0,1,2])
    ix=np.arange(3)
    y=np.array([True,False,True])
    p=analog(a,b,y,ix<2,ix==2,np.array([.5]))
    y[-1]=False
    q=analog(a,b,y,ix<2,ix==2,np.array([.5]))
    for k in p:
        np.testing.assert_array_equal(p[k],q[k])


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
        out["paired_month"]={k:dict(ci95=np.quantile(boot["analog"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["analog"]-boot[k],.05/3)))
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
    day_price=np.c_[paths[ix-1,-1],paths[ix]]
    fs,gs=shapes(np.diff(np.log(day_price),axis=1))
    availability=int(inp["additive"][when>=int(np.datetime64("2017","s").astype(int)),-1].sum())
    all_preds={k:[] for k in ("constant",*inp,"analog","lean","rich","sorted","shift","direct")}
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
        pp.update(analog(fs,gs,y,train,score,pp["additive"]))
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
    wins={k:sum(f["scores"]["analog"]["ba"]>f["scores"][k]["ba"] for f in folds.values())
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
