"""CLUSTER: causal grouping of volatility-scaled hourly events."""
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

from research.s3r_exotic.cushion import describe,check as check_cushion
from research.s3r_exotic.ember import compact

PROTOCOL="fc12b928cbfe0c0759314a633cd18b379f498e83"
BASE=("cut","reverse","topcount")


def events(r):
    past=np.lib.stride_tricks.sliding_window_view(np.abs(r),24,axis=1)[:,:-1]
    threshold=3*np.maximum(.25,np.median(past,axis=2))
    current=r[:,24:]
    return np.where(np.abs(current)>threshold,np.sign(current),0.)


def stats(q):
    n,w=q.shape
    last=w-1-(q[:,::-1]!=0).argmax(1)
    return np.c_[(q!=0).mean(1),q.mean(1),(q[:,:-1]*q[:,1:]).mean(1),
                 q[np.arange(n),last]*(last+1)/w]


def references(ts,p,i):
    lags=np.arange(96,-1,-1)
    expected=ts[i,None]-H1*lags
    j=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
    ok=(ts[j]==expected).all(axis=1)
    ret=1e4*np.diff(np.log(p[j]),axis=1)
    e=events(ret)
    q=e[:,-24:]
    u=stats(q)
    tail=ret[:,-24:]
    j0=np.argsort(-np.abs(tail),axis=1,kind="stable")[:,:4]
    f=np.zeros_like(tail)
    f[np.arange(len(f))[:,None],j0]=np.sign(np.take_along_axis(tail,j0,axis=1))
    arms={"cluster":u,"reverse":stats(np.c_[q[:,:-1][:,::-1],q[:,-1]]),
          "topcount":stats(f),"small":u[:,3:4],"rich":np.c_[u,stats(e[:,-12:]),stats(e)]}
    return {k:np.c_[np.where(ok[:,None],v,0.),ok] for k,v in arms.items()}


def check():
    check_cushion()
    rr=np.ones((1,96))
    rr[0,26:28]=4.
    q=events(rr)
    np.testing.assert_array_equal(q[0,:6],[0,0,1,1,0,0])
    rr[0,27:]*=30.
    np.testing.assert_array_equal(events(rr)[:,:3],q[:,:3])
    a=stats(np.array([[0,1,1,0,0,0]]))
    b=stats(np.array([[0,0,0,1,1,0]]))
    np.testing.assert_array_equal(a[:,:3],b[:,:3])
    assert b[0,3]>a[0,3]
    t=np.arange(100)*H1
    p=100*np.exp(np.cumsum(np.sin(np.arange(100)*.174)*.002))
    i=np.array([97])
    a=references(t,p,i)
    z=p*40
    z[98:]*=50
    b=references(t,z,i)
    for k in a:
        np.testing.assert_allclose(a[k],b[k],atol=1e-12)
    keep=np.arange(100)!=5
    b=references(t[keep],p[keep],np.array([96]))
    assert all(not x.any() for x in b.values())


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
    comparisons=[("cluster",b) for b in (*BASE,"hour","whole","small","rich")]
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
    features,mask=describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(mask,usable)
    base=np.c_[hour,pv["whole"]]
    cc=compact(features["cushion"])["post"]
    zs=references(ts,price,j[has])
    root=np.c_[base,cc]
    inputs={"hour":hour,"whole":base,"cut":root,
            **{name:np.c_[root,v] for name,v in zs.items()}}
    all_preds={k:[] for k in ("constant",*inputs)}
    all_t,all_y,all_prior=[],[],[]
    folds={}
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (year,year+1)]
        train=t<a-20*H1
        score=(t>=a)&(t<b)
        assert not (train&score).any() and t[train].max()+20*H1<t[score].min()
        prior=float(y[train].mean())
        pp={"constant":np.full(score.sum(),prior)}
        for name,f in inputs.items():
            pp[name]=ridge(f[train],f[score],y[train])
        folds[str(year)]=summary(t[score],y[score],prior,pp)
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,valid=int(zs["cluster"][score,-1].sum()))
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["cluster"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["cluster_vs_"+name]>0 for name in BASE)
        and min(years.values())>=4))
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
