"""COMPASS: relative seasonal hour references from preceding days"""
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

PROTOCOL="66b0391394af71c6b078c38495250084b176c6fd"
BASE=("cut","shift6","shift12")


def reference(ts,close,v,i,lag,days):
    r=np.r_[0.,1e4*np.diff(np.log(close))]
    step=np.r_[False,np.diff(ts)==H1]
    expected=ts[i,None]-(24*np.arange(1,days+1)[None,:]+lag)*H1
    j=np.minimum(len(ts)-1,np.searchsorted(ts,expected))
    good=np.all((ts[j]==expected)&step[j]&(v[j]>0),axis=1)
    h=r[j]
    x=r[i]
    act=np.tanh(np.log(np.where(v[i]>0,v[i],1.)/
                       np.where(good,np.median(v[j],axis=1),1.)))
    signed=np.tanh((x-np.median(h,axis=1))/np.maximum(.25,np.median(np.abs(h),axis=1)))
    deviation=.5*np.sign(np.abs(x[:,None])-np.abs(h)).mean(1)
    return np.c_[np.where(good[:,None],np.c_[signed,deviation,act,act*np.sign(x)],0),good]


def references(ts,close,v,i):
    a={}
    for lag,name in ((0,"compass"),(6,"shift6"),(12,"shift12")):
        short=reference(ts,close,v,i,lag,7)
        long=reference(ts,close,v,i,lag,28)
        a[name]=np.c_[short,long]
        if lag==0:
            a["short"]=short
    return a


def check():
    check_cushion()
    h=np.arange(1000,dtype=np.int64)*H1
    rng=np.random.default_rng(20261206)
    p=100+rng.random(len(h))
    v=1+rng.random(len(h))
    i=np.array([999-1])
    q=references(h,p,v,i)
    assert all((u[:,4]==1).all() for u in q.values())
    zz=references(h,p*3000,v*20,i)
    for k in q:
        np.testing.assert_allclose(q[k],zz[k],atol=1e-10)
    p[-1]*=43;v[-1]*=4
    zz=references(h,p,v,i)
    for k in q:
        np.testing.assert_array_equal(q[k],zz[k])
    j=998-24*5
    vv=v.copy(); vv[j]=0
    assert not reference(h,p,vv,i,0,7).any()
    keep=np.arange(len(h))!=j-1
    assert not reference(h[keep],p[keep],v[keep],i-1,0,7).any()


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
    comparisons=[("compass",b) for b in (*BASE,"hour","whole","short")]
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
    zs=references(ts,price,vol,j[has])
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),last_training_label=int(t[train].max()),prior=prior,
                               reference_counts={name:v[score,4::5].sum(0).astype(int).tolist() for name,v in zs.items()})
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["compass"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["compass_vs_"+name]>0 for name in BASE)
        and min(years["shift6"],years["shift12"])>=4))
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
