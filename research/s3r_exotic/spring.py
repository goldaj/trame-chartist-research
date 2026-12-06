"""SPRING: causal range breaches and observable rejection on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "64d1cbb84d7f6a014f06f054c1562658e902c47c"


from datetime import datetime
import csv
import gzip
from research.s3r_exotic.tide import clock


def ohlcv(path,ts,close,vol):
    result=[]
    with gzip.open(path,"rt",encoding="utf-8",newline="") as stream:
        r=csv.reader(stream)
        assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in r:
            if row[0][:4]>="2022":
                break
            result.append((int(datetime.fromisoformat(row[0]).timestamp()),*map(float,row[1:6])))
    a=np.asarray(result)
    np.testing.assert_array_equal(a[:,[0,4,5]],np.column_stack((ts,close,vol)))
    assert np.isfinite(a[:,1:]).all() and (a[:,1:5]>0).all()
    assert np.all(a[:,2]>=np.maximum(a[:,1],a[:,4])) and np.all(a[:,3]<=np.minimum(a[:,1],a[:,4]))
    return 1e4*np.log(a[:,1:5]).T


def spring(i,h,l,c,sym=False):
    pack=[]
    for w in (4,12,20):
        prev=i[:,None]+np.arange(-w,0)
        U=h[prev].max(axis=1)
        L=l[prev].min(axis=1)
        B=np.maximum(U-L,.25)
        p=np.clip((c[i]-(U+L)/2)/B,-4,4)
        u=np.clip((h[i]-U)/B,0,4)
        d=np.clip((L-l[i])/B,0,4)
        rh=np.where(c[i]<=U,u,0.)
        rl=np.where(c[i]>=L,d,0.)
        pack.extend((p,u-d,rh-rl) if sym else (p,u,d,rh,rl))
    return np.column_stack(pack)


def check():
    h,l,c=np.ones(22),-np.ones(22),np.zeros(22)
    h[20]=2;l[20]=-2
    i=np.array([20])
    a=spring(i,h,l,c)
    assert a[0,1]==a[0,2]==a[0,3]==a[0,4]==.5
    np.testing.assert_array_equal(spring(i,-l,-h,-c,True),-spring(i,h,l,c,True))
    h[-1]=99;l[-1]=-99;c[-1]=42
    np.testing.assert_array_equal(a,spring(i,h,l,c))
    c[20]=2
    assert spring(i,h,l,c)[0,3]==0


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts, close, vol=read("H1",folder)
    oo,hh,ll,cc=ohlcv(files(folder,"H1")[0],ts,close,vol)
    j,k,have=cohort(ts,close,vol)
    lim=ts[j]+2*H1
    data=[]
    for mask in (lim<START_MONITOR,lim>=START_MONITOR):
        sel=mask&have
        i=j[sel]
        x=1e4*np.diff(np.log(close[i[:,None]+np.arange(-20,1)]),axis=1)
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0,i))
    (x,y,tx,_,ix),(z,yz,tz,available,iz)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    ax,az=np.c_[orbit_fields(x,4),clock(tx-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    a,b=spring(ix,hh,ll,cc),spring(iz,hh,ll,cc)
    h0,l0=np.maximum(oo,cc),np.minimum(oo,cc)
    inputs={
        "ridge20":(x,z),
        "anchor8":(ax,az),
        "symmetric17":(np.c_[ax,spring(ix,hh,ll,cc,True)],np.c_[az,spring(iz,hh,ll,cc,True)]),
        "asymmetric23":(np.c_[ax,a],np.c_[az,b]),
        "body23":(np.c_[ax,spring(ix,h0,l0,cc)],np.c_[az,spring(iz,h0,l0,cc)]),
    }
    def counts(t):
        z=t.reshape(len(t),3,5)
        return dict(n=len(t),up_reject=(z[:,:,3]>0).sum(axis=0).tolist(),
                    down_reject=(z[:,:,4]>0).sum(axis=0).tolist(),
                    dual_breach=((z[:,:,1]>0)&(z[:,:,2]>0)).sum(axis=0).tolist())
    coverage={"train":counts(a),"monitor":counts(b)}
    pred={"constant":np.full(len(z),rate),**{k:ridge(u,v,y) for k,(u,v) in inputs.items()}}
    um,g=np.unique(month(tz),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(um),size=(2000,len(um)))
    agg,boot={},{}
    for k,p in pred.items():
        c=confusion(yz,p,rate)
        block=np.array([c[g==i].sum(axis=0) for i in range(len(um))])
        boot[k]=ba(block[draws].sum(axis=1))
        agg[k]=dict(ba=float(ba(c.sum(axis=0))),brier=float(np.mean((p-yz)**2)),
                    ci95=np.quantile(boot[k],[.025,.975]).tolist(),ba_target_volume_positive=float(ba(c[available].sum(axis=0))))
    diffs={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist()
           for a,b in (("asymmetric23","anchor8"),("asymmetric23","body23"),("asymmetric23","symmetric17"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,coverage=coverage,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           predictions_content_sha256=h.hexdigest(),column_counts={k:dict(n=u.shape[1],constant=int((np.ptp(u,axis=0)==0).sum()),
            unique=len({sha256(col.tobytes()).hexdigest() for col in u.T})) for k,(u,_) in inputs.items()})
    (out/"metrics.json").write_text(json.dumps(r,indent=2,sort_keys=True)+"\n")
    for k,s in agg.items():
        print(f"{k:16} {s['ba']*100:.3f}% {s['brier']:.6f}")
    print(diffs)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.data,args.out)
