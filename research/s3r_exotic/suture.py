"""SUTURE: cumulative event states and smooth clock controls on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "d8077cf8ae0dcd5431c1e117f51fab00ebc49a68"


from research.s3r_exotic.tide import clock
from math import copysign


def stream(ts,r):
    th=np.array([3.,6.,12.])
    mu=1-np.exp2(-1/24)
    al=(1-np.exp2(-1/np.array([6.,24.,72.])))[:,None]
    p=n=np.zeros(3)
    mark=np.zeros(3)
    at=np.full(3,-1)
    ew=np.zeros((3,3))
    scale=.25
    since=0
    event=np.zeros((len(r),13))
    continuous=np.zeros((len(r),10))
    for j in range(1,len(r)):
        if ts[j]-ts[j-1]!=H1:
            p=n=np.zeros(3)
            mark=np.zeros(3)
            at=np.full(3,-1)
            ew=np.zeros((3,3))
            scale=.25
            since=0
            continue
        rj=float(r[j])
        z=max(-8,min(8,rj/max(.25,scale)))
        scale=(1-mu)*scale+mu*abs(rj)
        since+=1
        p=np.maximum(0,p+z-.2)
        n=np.maximum(0,n-z-.2)
        fire=np.maximum(p,n)>=th
        mark=np.where(fire,np.where(p>=n,1.,-1.),mark)
        at=np.where(fire,j,at)
        p=np.where(fire,0,p)
        n=np.where(fire,0,n)
        ew=(1-al)*ew+al*np.array([z,abs(z),copysign(1,z) if z else 0])
        if since>=24:
            event[j,:12]=np.column_stack((mark,np.where(at>=0,np.minimum(168,j-at)/168,1),(p-n)/th,(p+n)/th)).ravel()
            event[j,-1]=1
            continuous[j,:9]=ew.ravel()
            continuous[j,-1]=1
    return event,continuous


def check():
    t=np.arange(80)*H1
    r=np.r_[0.,np.ones(79)]
    a,b=stream(t,r)
    assert not a[23].any() and a[24,0]==1
    r[51:]*=-10
    np.testing.assert_array_equal(a[:51],stream(t,r)[0][:51])
    t[51:]+=H1
    assert not stream(t,r)[0][51:75].any()


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts, close, vol=read("H1",folder)
    event,cont=stream(ts,np.r_[0.,1e4*np.diff(np.log(close))])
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
    a,b=event[ix],event[iz]
    foil=a.copy()
    cols=np.array([0,1,4,5,8,9])
    months=month(tx)
    for m in np.unique(months):
        j=np.flatnonzero((months==m)&(a[:,-1]>0))
        foil[np.ix_(j,cols)]=np.roll(foil[np.ix_(j,cols)],len(j)//2,axis=0)
    inputs={
        "ridge20":(x,z),
        "anchor8":(ax,az),
        "suture3":(np.c_[ax,a[:,[0,1,2,3,12]]],np.c_[az,b[:,[0,1,2,3,12]]]),
        "suturefull":(np.c_[ax,a],np.c_[az,b]),
        "smooth":(np.c_[ax,cont[ix]],np.c_[az,cont[iz]]),
        "suturefoil":(np.c_[ax,foil],np.c_[az,b]),
    }
    coverage={"train":int(a[:,-1].sum()),"monitor":int(b[:,-1].sum())}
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
           for a,b in (("suturefull","anchor8"),("suturefull","smooth"),("suturefull","suturefoil"))}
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
