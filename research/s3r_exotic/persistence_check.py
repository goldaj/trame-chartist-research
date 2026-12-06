"""PERSISTENCE: frozen forecast sensitivity over the unfolding next hour."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.rift import validate_minute_sources
from research.s3r_exotic.reckon import record

PROTOCOL="90fa2dab2c2241e1ca2898416327eafe38ab30a0"


def marks(end,ts,p,mt,mp):
    start=end-H1
    j=np.minimum(np.searchsorted(ts,start),len(ts)-1)
    assert np.array_equal(ts[j],start)
    h=p[j]
    want=end[:,None]-60*np.arange(5,0,-1)
    m=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    q=mp[m]
    good=np.all(mt[m]==want,axis=1)&(np.isfinite(q)&(q>0)).all(1)&(np.abs(1e4*np.log(q[:,-1]/h))<=1.)
    return h,np.median(q,axis=1),good


def destination(end,mt,mp):
    horizon=np.array([1,5,15,30])
    want=end[:,None]-H1+60*(horizon-1)
    j=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    p=mp[j]
    return p,np.all(mt[j]==want,axis=1)&(np.isfinite(p)&(p>0)).all(axis=1)


def check():
    mt=np.arange(121)*60
    ts=np.array([0,H1])
    p=np.full(121,1.)
    p[55:60]=[1.,2.,3.,4.,5.]
    p[-1]=99.
    a,b,ok=marks(np.array([H1]),ts,np.array([5.,1.]),mt,p)
    np.testing.assert_array_equal(a,[5.])
    np.testing.assert_array_equal(b,[3.])
    np.testing.assert_array_equal(ok,[True])
    p[60:]*=41.
    x,y,v=marks(np.array([H1]),ts,np.array([5.,1.]),mt,p)
    for m,n in ((a,x),(b,y),(ok,v)):
        np.testing.assert_array_equal(m,n)
    p1,ok1=destination(np.array([2*H1]),mt,np.arange(len(mt),dtype=float)+1.)
    np.testing.assert_array_equal(p1,[[61.,65.,75.,90.]])
    assert ok1[0]
    keep=np.arange(121)!=56
    np.testing.assert_array_equal(marks(np.array([H1]),ts,np.array([5.,1.]),mt[keep],p[keep])[2],[False])


def assess(y,pp,prior):
    return {"bal_accuracy":float(ba(confusion(y,pp,prior).sum(0))),
            "brier":float(np.mean((y-pp)**2))}


def run(folder,root,manifest,out):
    check()
    a,ha=record(root,54)
    b,hb=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,p0=(a[k] for k in ("t","y","prior"))
    assert len(t)==43800 and np.all(t[:-1]<t[1:]) and t.max()<int(np.datetime64("2022","s").astype(int))
    pp={"cut":a["cut"],"censor":b["min5"]}
    baseline={k:assess(y,p,p0) for k,p in pp.items()}
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts,p,_=read("H1",folder)
    mt,mp,_=read("M1",folder)
    h0,m0,valid0=marks(t-H1,ts,p,mt,mp)
    h1,m1,valid1=marks(t,ts,p,mt,mp)
    np.testing.assert_array_equal(h1>h0,y)
    short,svp=destination(t,mt,mp)
    ok=valid0&valid1&svp
    price=np.c_[short,h1]
    mo=month(t[ok]); months=np.unique(mo)
    assert len(months)==60
    yr=t[ok].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    result={}
    gaps={}
    variants=[(prefix+str(k),p>z) for prefix,z in (("close",h0),("median",m0))
              for k,p in zip((1,5,15,30,60),price.T)]
    for name,q in variants:
        a0=q[ok]
        boot={}
        scores={}
        for k,p in pp.items():
            c=confusion(a0,p[ok],p0[ok])
            mm=np.array([c[mo==m].sum(0) for m in months])
            boot[k]=ba(mm[draws].sum(1))
            scores[k]=assess(a0,p[ok],p0[ok])
        gap=scores["cut"]["bal_accuracy"]-scores["censor"]["bal_accuracy"]
        gaps[name]=boot["cut"]-boot["censor"]
        result[name]=dict(flips=int((a0!=y[ok]).sum()),positive=float(a0.mean()),scores=scores,gap=gap,
                          gap_ci95=np.quantile(gaps[name],[.025,.975]).tolist(),
                          annual_flip={str(ay):int(((a0!=y[ok])&(yr==ay)).sum()) for ay in np.unique(yr)})
    impacts={}
    for name in ("close","median"):
        late=name+"60"; early=name+"5"
        d=gaps[late]-gaps[early]
        impacts[name]=dict(effect=result[late]["gap"]-result[early]["gap"],
                           ci95=np.quantile(d,[.025,.975]).tolist(),
                           adjusted_ci=np.quantile(d,[.0125,.9875]).tolist())
    payload=dict(n_original=len(t),n_common=int(ok.sum()),n_valid_start=int(valid0.sum()),n_valid_end=int(valid1.sum()),
                 protocol=PROTOCOL,upstream_content_sha256={"54":ha,"115":hb},source_sha256=SOURCE,
                 minute_hashes=minute_hashes,numpy=np.__version__,baseline=baseline,diagnostic=result,
                 impact=impacts,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"coverage":payload["n_common"],"diagnostic":result,"impacts":impacts}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.manifest,a.out)
