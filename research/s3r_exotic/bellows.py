"""BELLOWS: pre-established intrahour range compression and release"""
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

from research.s3r_exotic.wick import read_ohlc,check as check_wick
from research.s3r_exotic.cushion import describe as cushion_describe
from research.s3r_exotic.ember import compact

PROTOCOL="212cad315d87f0c05476518cb9c0aeb873c8f7a6"
BASE=("cut","recentered","unsigned")


def rails(lo,hi):
    return lo.min(1),hi.max(1)


def release(a,b,c,last):
    la,ha=a
    lb,hb=b
    lc,hc=c
    wa,wb,wc=[np.maximum(.25,hi-lo) for lo,hi in (a,b,c)]
    def extension(lo,hi,q,z):
        return np.clip((np.maximum(0,z-hi)-np.maximum(0,lo-q))/wb,-4,4)
    head=np.c_[np.tanh(np.log(wb/wa)),np.tanh(np.log(wc/wb))]
    actual=np.c_[extension(lb,hb,lc,hc),extension(lb,hb,last,last)]
    mid=.5*(la+ha)
    span=.5*(hb-lb)
    shift=np.c_[extension(mid-span,mid+span,lc,hc),extension(mid-span,mid+span,last,last)]
    return np.c_[head,actual],np.c_[head,shift],np.c_[head,np.abs(actual)]


def describe(ts,close,mt,data):
    times=ts[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    o,h,l,c=data[pos].transpose(2,0,1)
    good=(np.isfinite(data[pos]).all(2)&(l>0)&(h>=np.maximum(o,c))&(l<=np.minimum(o,c)))
    cc=np.where(np.isfinite(c)&(c>0),c,1.)
    mask=np.all(mt[pos]==times,axis=1)&(np.abs(1e4*np.log(cc[:,-1]/close))<=1.)&good.all(1)
    lp,hp,cp=[1e4*np.log(np.where(good,z,1.)) for z in (l,h,c)]
    blocks=[]
    for w in (5,10,20):
        a,b,d=[rails(lp[:,sl],hp[:,sl]) for sl in (slice(-3*w,-2*w),slice(-2*w,-w),slice(-w,None))]
        blocks.append(release(a,b,d,cp[:,-1]))
    def neutral(v):
        return np.c_[np.where(mask[:,None],v,0.),mask]
    return {**{name:neutral(np.column_stack([q[k] for q in blocks]))
               for k,name in enumerate(("bellows","recentered","unsigned"))},"frugal":neutral(blocks[1][0])},mask


def check():
    check_wick()
    def pair(a,b):
        return np.array([a]),np.array([b])
    a,b,c=pair(0,10),pair(7,9),pair(6,12)
    last=np.array([8.])
    s,shift,u=release(a,b,c,last)
    assert s[0,2]==1. and s[0,3]==0.
    np.testing.assert_array_equal(s[:,:2],shift[:,:2])
    np.testing.assert_allclose(s*np.array([1.,1.,-1.,-1.]),
        release(pair(-10,0),pair(-9,-7),pair(-12,-6),-last)[0])
    assert not release(a,a,a,np.array([3.]))[0].any()
    assert s[0,3]!=release(a,b,c,np.array([10.]))[0][0,3]
    t=np.arange(61)*60; p=100+np.random.default_rng(16).uniform(0,1,61)
    q=np.c_[p,p*1.001,p*.999,p]
    v,m=describe(np.array([0]),p[59:60],t,q)
    q[-1]*=43
    z,_=describe(np.array([0]),p[59:60],t,q)
    for k in v:
        np.testing.assert_array_equal(v[k],z[k])
    assert m[0]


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
    comparisons=[("bellows",b) for b in (*BASE,"hour","whole","frugal")]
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
    w,mask=describe(ts[j[has]],price[j[has]],mt,ohlc)
    shock,cm=cushion_describe(ts[j[has]],price[j[has]],mt,mp)
    np.testing.assert_array_equal(usable,cm)
    assert np.all(~mask|usable)
    base=np.c_[hour,pv["whole"]]
    root=np.c_[base,compact(shock["cushion"])["post"]]
    inputs={"hour":hour,"whole":base,"cut":root,**{name:np.c_[root,v] for name,v in w.items()}}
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
    years={name:int(sum(f["scores"]["bellows"]["ba"]>f["scores"][name]["ba"]
                       for f in folds.values())) for name in BASE}
    pooled["diagnostic"]=dict(years_positive=years,passes=bool(
        all(pooled["lower_corrected"]["bellows_vs_"+name]>0 for name in BASE)
        and min(years["recentered"],years["unsigned"])>=4))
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
