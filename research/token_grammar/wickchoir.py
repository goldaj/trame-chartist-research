"""Causal OHLCV shape at multiple candle scales; H1-330."""
import argparse,csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

PROTOCOL="91e4e3f54d36537c9bfc705bb9b97c4849fb82b2"
DAY=86400
END=1640995200

def read(interval,folder,step):
    t=array("q")
    cols=[array("d") for _ in range(5)]
    for p in tr.files(folder,interval):
        with gzip.open(p,"rt",encoding="utf-8",newline="") as f:
            r=csv.reader(f)
            assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
            for row in r:
                if row[0][:4]>="2022":
                    break
                assert row[0].endswith("+00:00")
                z=int(datetime.fromisoformat(row[0]).timestamp())
                assert z%step==0 and (not t or z+step>t[-1])
                t.append(z+step)
                for col,v in zip(cols,row[1:6]): col.append(float(v))
    a=np.stack(cols,axis=1)
    o,h,l,c,v=a.T
    assert np.isfinite(a).all() and (l>0).all() and (v>=0).all()
    assert ((l<=np.minimum(o,c))&(h>=np.maximum(o,c))).all()
    return np.asarray(t),a

def bars(t,x,by,step):
    assert by%step==0
    n=by//step
    k=np.flatnonzero((t%by==0)&(np.arange(len(t))>=n-1))
    use=k[:,None]-np.arange(n-1,-1,-1)
    good=np.all(t[use]==t[k,None]-step*np.arange(n-1,-1,-1),axis=1)
    k,use=k[good],use[good]
    q=x[use]
    return t[k],np.c_[q[:,0,0],q[:,:,1].max(1),q[:,:,2].min(1),q[:,-1,3],q[:,:,4].sum(1)]

def glyph(a):
    o,h,l,c,v=np.moveaxis(a,-1,0)
    d=h-l
    body=np.divide(c-o,d,out=np.zeros_like(d),where=d>0)
    w=np.divide(np.minimum(o,c)-l-(h-np.maximum(o,c)),d,out=np.zeros_like(d),where=d>0)
    total=v.sum(1)
    weighted=lambda z:np.divide((z*v).sum(1),total,out=np.zeros_like(total),where=total>0)
    return np.round(np.c_[w.mean(1),weighted(w),weighted(body)],12)

def take(t,a,end,step,n,asof=False):
    a0=np.searchsorted(t,end,side="right")-1
    k=np.clip(a0,0,len(t)-1)
    z=t[k] if asof else end
    look=z[:,None]-np.arange(n-1,-1,-1)*step
    i=np.minimum(np.searchsorted(t,look),len(t)-1)
    ok=(a0>=0)&(t[i]==look).all(1)
    if asof: ok&=(end-z>=0)&(end-z<step)
    return glyph(a[i]),ok

def check():
    tr.check()
    a=np.array([[[10.,11.,7.,10.,4.],[10.,11.,9.,10.,1.]]])
    b=np.array([[[10.,13.,9.,10.,4.],[10.,11.,9.,10.,1.]]])
    np.testing.assert_array_equal(a[:,:,3],b[:,:,3])
    np.testing.assert_array_equal(glyph(a),-glyph(b))
    np.testing.assert_array_equal(glyph(a),glyph(a*np.array([17,17,17,17,5.])))
    t=np.arange(1,7)*60
    x=np.repeat(a[0,:1],len(t),axis=0)
    q,ok=take(t,x,np.array([180]),60,3)
    assert ok.all() and not take(t[t!=120],x[t!=120],np.array([180]),60,3)[1].any()
    x[3:]=b[0,0]
    np.testing.assert_array_equal(q,take(t,x,np.array([180]),60,3)[0])
    assert len(bars(t,x,180,60)[0])==2 and len(bars(t[t!=120],x[t!=120],180,60)[0])==1

def summary(t,y,prior,pred):
    months,inv=np.unique(tr.month(t),return_inverse=True)
    draws=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
    out={};boot={}
    for k,v in pred.items():
        tab=tr.confusion(y,v,prior)
        b=np.array([tab[inv==i].sum(0) for i in range(len(months))])
        boot[k]=tr.ba(b[draws].sum(1))
        out[k]=dict(ba=float(tr.ba(tab.sum(0))),brier=float(np.mean((v-y)**2)),
                 changed_vs_reference=int(np.count_nonzero((v>prior)!=(pred["base"]>prior))))
    d={}
    for k in pred.keys()-{"cross"}:
        z=boot["cross"]-boot[k]
        d[f"cross-{k}"]=dict(delta=out["cross"]["ba"]-out[k]["ba"],ci95=np.quantile(z,[.025,.975]).tolist(),
              lower_corrected=float(np.quantile(z,.05/(len(pred)-1))))
    return dict(n=len(t),scores=out,paired_month=d)

def run(folder,manifest,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,manifest)
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    o=t-tr.H1
    assert len(t)==43800 and t.max()<END
    mt,mx=read("M1",folder,60)
    ht,hx=read("H1",folder,3600)
    dt,dx=bars(ht,hx,DAY,3600)
    a,aa=take(mt,mx,o-120,60,30)
    lag_a,la=take(mt,mx,o-DAY-120,60,30)
    b,bb=take(ht,hx,o,3600,6)
    lag_b,lb=take(ht,hx,o-DAY,3600,6)
    c,cc=take(dt,dx,o,DAY,7,True)
    ok=aa&bb&cc&la&lb
    basic=np.c_[a,b,c]
    obs=dict(fine=a,native=b,coarse=c,concat=basic,cross=np.c_[basic,a*b,a*c,b*c],
             shift=np.c_[basic,lag_a*b,lag_a*c,lag_b*c],duplicated=np.tile(basic/np.sqrt(2),2))
    predictions={k:q.copy() for k in ("base",*obs)}
    month=tr.month(t)
    joined=np.zeros(len(t),bool)
    for m in np.unique(month):
        cut=int(m.astype("datetime64[s]").astype(int))
        trn=ok&(t<cut-20*3600)
        ev=ok&(month==m)
        if trn.sum()<720 or not ev.any(): continue
        joined|=ev
        for k,v in obs.items(): predictions[k][ev]=tr.fit(v,q,y,trn,ev)
    assert joined.any() and all(np.array_equal(z[~joined],q[~joined]) for z in predictions.values())
    err=float(np.max(np.abs(predictions['concat']-predictions['duplicated'])))
    assert err<1e-12
    np.testing.assert_array_equal(predictions['concat']>p,predictions['duplicated']>p)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,m1_sha256=pins,reference_sha256=ref,
           valid=[int(z.sum()) for z in (aa,bb,cc,la,lb,ok)],adjustable=int(joined.sum()),alias_max_error=err,
           pooled=summary(t,y,p,predictions),matched=summary(t[joined],y[joined],p[joined],{k:z[joined] for k,z in predictions.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=joined,**predictions)
    print(json.dumps(r["pooled"]["scores"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    a=p.parse_args()
    run(a.data,a.manifest,a.out)
