"""WICK: minute OHLC intrabar geometry beyond closing ranks"""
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

from array import array
import csv
from datetime import datetime
import gzip

PROTOCOL="91957b0927955523e2d8b9e8493ec0cb40457fd5"
BASE=("whole","pseudo","rolled")


def read_ohlc(folder):
    t=array("q")
    vals=[array("d") for _ in range(4)]
    for p in files(folder,"M1"):
        with gzip.open(p,"rt",encoding="utf-8",newline="") as stream:
            rdr=csv.reader(stream)
            assert next(rdr)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in rdr:
                if row[0][:4]>="2022":
                    return np.asarray(t),np.column_stack(vals)
                ts=int(datetime.fromisoformat(row[0]).timestamp())
                assert row[0].endswith("+00:00") and ts%60==0 and (not t or t[-1]<ts)
                t.append(ts)
                for col,v in zip(vals,row[1:5]):
                    col.append(float(v))
    return np.asarray(t),np.column_stack(vals)


def anatomy(o,h,l,c):
    return 1e4*np.log(h/np.maximum(o,c)),1e4*np.log(np.minimum(o,c)/l),1e4*np.log(c/o)


def summarize(u,l,b):
    w=b.shape[1]
    d=np.maximum(.25,(u+l+np.abs(b)).sum(1))
    s=l-u
    return np.c_[u.sum(1)/d,l.sum(1)/d,s@(np.arange(1,w+1)/w)/d,(s*np.sign(b)).sum(1)/d]


def describe(ts,close,mt,data):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    o,h,l,c=data[pos].transpose(2,0,1)
    good=(np.isfinite(data[pos]).all(2)&(l>0)&(h>=np.maximum(o,c))&(l<=np.minimum(o,c)))
    cc=np.where(np.isfinite(c)&(c>0),c,1.)
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(cc[:,-1]/close))<=1.)&good.all(1)
    o,h,l,c=(np.where(good,z,1.) for z in (o,h,l,c))
    chunks=[[],[],[]]
    for w in (5,10,20):
        aa,hh,ll,zz=(z[:,-w:] for z in (o,h,l,c))
        prev=c[:,-w-1:-1]
        u,d,b=anatomy(aa,hh,ll,zz)
        pu,pd,pb=anatomy(aa,np.maximum(np.maximum(aa,zz),prev),np.minimum(np.minimum(aa,zz),prev),zz)
        chunks[0].append(summarize(u,d,b))
        chunks[1].append(summarize(pu,pd,pb))
        chunks[2].append(summarize(np.roll(u,w//2,axis=1),np.roll(d,w//2,axis=1),b))
    return {k:np.c_[np.where(mask[:,None],np.column_stack(v),0.),mask]
            for k,v in zip(("wick","pseudo","rolled"),chunks)},mask


def check():
    check_rift()
    o,h,l,c=map(lambda z:np.array([z],dtype=float),([10,20,20],[12,24,24],[9,18,19],[11,22,21]))
    u,d,b=anatomy(o,h,l,c)
    uu,dd,bb=anatomy(1/o,1/l,1/h,1/c)
    for x,z in zip((u,d,b),(dd,uu,-bb)):
        np.testing.assert_allclose(x,z,atol=1e-10)
    np.testing.assert_allclose(summarize(u,d,b)[:,:2],
        summarize(np.roll(u,1,1),np.roll(d,1,1),b)[:,:2])
    pu,pd,_=anatomy(np.array([[10.]]),np.array([[12.]]),np.array([[10.]]),np.array([[11.]]))
    np.testing.assert_allclose(pu,1e4*np.log(12/11))
    assert not pd.any()
    t=np.arange(61)*60; p=100+np.random.default_rng(16).uniform(0,1,61)
    q=np.c_[p,p*1.001,p*.999,p]
    v,m=describe(np.array([0]),p[59:60],t,q)
    q[-1]*=43
    z,_=describe(np.array([0]),p[59:60],t,q)
    for k in v:
        np.testing.assert_array_equal(v[k],z[k])
    q[50,1]=.9*q[50,0]
    z,n=describe(np.array([0]),p[59:60],t,q)
    assert m[0] and not n[0] and all(not x.any() for x in z.values())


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
    comparisons=[("wick",b) for b in (*BASE,"hour","wick_only")]
    delta={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist() for a,b in comparisons}
    corrected={a+"_vs_"+b:float(np.quantile(boot[a]-boot[b],.05/len(BASE))) for a,b in comparisons if b in BASE}
    return dict(scores=score,attribution_delta_ci95=delta,lower_corrected=corrected,n=len(y),months=len(months))



def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,price,vol=read("H1",folder)
    mt,ohlc=read_ohlc(folder)
    mp=ohlc[:,3]
    j,k,has=cohort(ts,price,vol)
    t=ts[j[has]]+2*H1
    x=1e4*np.diff(np.log(price[j[has,None]+np.arange(-20,1)]),axis=1)
    y=price[k[has]]>price[j[has]]
    assert len(y)==78299
    o=fields(x,4)
    hour=np.c_[o,clock(t-H1)[:,:4]]
    pv,usable=pivot_describe(ts[j[has]],price[j[has]],mt,mp)
    features,mask=describe(ts[j[has]],price[j[has]],mt,ohlc)
    assert np.all(~mask|usable)
    base=np.c_[hour,pv["whole"]]
    inputs={"hour":hour,"whole":base,"wick_only":np.c_[hour,features["wick"]],
            **{name:np.c_[base,v] for name,v in features.items()}}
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
        folds[str(year)].update(train_n=int(train.sum()),joined=int(usable[score].sum()),ohlc=int(mask[score].sum()),last_training_label=int(t[train].max()),prior=prior)
        for k,p in pp.items():
            all_preds[k].append(p)
        all_t.append(t[score]);all_y.append(y[score]);all_prior.append(np.full(score.sum(),prior))
    t,y,pri=map(np.concatenate,(all_t,all_y,all_prior))
    assert np.all(t[:-1]<t[1:])
    pp={k:np.concatenate(p) for k,p in all_preds.items()}
    pooled=summary(t,y,pri,pp)
    years={name:int(sum(f["scores"]["wick"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["wick_vs_"+name]>0 for name in BASE)
        and years["rolled"]>=4))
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
