"""DECAY: frozen temporal weighting of rank decoder"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock

from research.s3r_exotic.rift import join,validate_minute_sources,check as check_rift

from research.s3r_exotic.pivot import describe as pivot_describe

from research.s3r_exotic.gate import volatility,encode,check as check_gate

PROTOCOL="32efccb90e86925b5a6a2ddf8906f1d66069007a"
BASE=("main","reverse","matched")


def weighting(t,half):
    assert np.all(t[:-1]<t[1:])
    w=np.exp2((t-t[-1])/(24*H1*half))
    return w/w.sum()


def weighted_ridge(a,b,y,w):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=(a-mean)/norm
    z=(b-mean)/norm
    x=x-w@x
    yy=y-w@y
    fit=np.linalg.solve(x.T @ (w[:,None]*x)+.1*np.eye(x.shape[1]),x.T @ (w*yy))
    return np.clip(y.mean()+z@fit,0,1)


def check():
    check_gate()
    rng=np.random.default_rng(20261206)
    t=np.arange(80)*H1
    a=rng.normal(size=(80,4))
    y=rng.integers(2,size=80)
    fit=t<60*H1
    p=weighting(t[fit],180)
    np.testing.assert_allclose(p.sum(),1.)
    assert (p>0).all() and (p[1:]>p[:-1]).all()
    np.testing.assert_allclose(1/(p@p),1/(p[::-1]@p[::-1]))
    np.testing.assert_allclose(weighted_ridge(a[fit],a[~fit],y[fit],np.full(fit.sum(),1/fit.sum())),
                               ridge(a[fit],a[~fit],y[fit]),atol=1e-14)
    z=a[~fit].copy()
    expected=weighted_ridge(a[fit],z,y[fit],p)
    a[~fit]+=1e6
    y[~fit]=1-y[~fit]
    np.testing.assert_array_equal(expected,weighted_ridge(a[fit],z,y[fit],weighting(t[fit],180)))


def summary(t,y,prior,pred):
    months,g=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}
    boot={}
    for k,p in pred.items():
        c=confusion(y,p,prior)
        blocks=np.array([c[g==i].sum(axis=0) for i in range(len(months))])
        boot[k]=ba(blocks[draws].sum(axis=1))
        score[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-y)**2)),
                      ci95=np.quantile(boot[k],[.025,.975]).tolist())
    comparisons=[("decay365",b) for b in (*BASE,"hour")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    j,k,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    pv,usable=pivot_describe(ts[j[has]],price[j[has]],mt,mp)
    i=j[has]
    lp=np.log(price)
    features=encode(hour,pv["whole"],volatility(ts,lp,i,0),volatility(ts,lp,i,24))["main"]
    all_preds={k:[] for k in ("constant","hour","main","decay180","decay365","decay720","reverse","matched")}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        pp["hour"]=ridge(hour[train],hour[score],y[train])
        pp["main"]=ridge(features[train],features[score],y[train])
        train_x,test_x,ty=features[train],features[score],y[train]
        weight={k:weighting(t[train],k) for k in (180,365,720)}
        for days,w in weight.items():
            pp["decay"+str(days)]=weighted_ridge(train_x,test_x,ty,w)
        w=weight[365]
        n_eff=float(1/(w@w))
        recent=max(1,int(round(n_eff)))
        step=np.zeros_like(w)
        step[-recent:]=1/recent
        pp["reverse"]=weighted_ridge(train_x,test_x,ty,w[::-1])
        pp["matched"]=weighted_ridge(train_x,test_x,ty,step)
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),
            last_training_label=int(t[train].max()),prior=prior,effective_n=n_eff,matched_n=recent)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["decay365"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["decay365_vs_"+name]>0 for name in BASE)
        and years["main"]>=4))
    proof=dict(t=t,y=y,prior=pri,**pp)
    h=sha256()
    for k,v in proof.items():
        h.update(k.encode())
        h.update(v.tobytes())
    manifest=dict(minute_hashes=minute_hashes,folds=folds,pooled=pooled,protocol=PROTOCOL,source_sha256=SOURCE,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest(),
                  numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**proof)
    (out/"metrics.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for name,f in list(folds.items())+[("pooled",pooled)]:
        print(name,f["n"],{k:round(s["ba"]*100,4) for k,s in f["scores"].items()},f.get("diagnostic",{}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,default=Path("research/data/reference/bitstamp_source_manifest.json"))
    args=p.parse_args()
    run(args.data,args.out,args.manifest)
