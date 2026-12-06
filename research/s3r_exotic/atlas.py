"""ATLAS: unsupervised causal market prototypes on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "0b17cf087b3234339c8fe00a4e8fd61e375ad2e8"


from research.s3r_exotic.tide import clock


def descriptors(x):
    base=np.maximum(.25,np.median(np.abs(x),axis=1))
    parts=[orbit_fields(x,4)]
    for n in (1,4,8,20):
        z=x[:,-n:]
        mag=np.abs(z)
        parts.append(np.c_[z.sum(axis=1)/np.maximum(.25,mag.sum(axis=1)),np.median(mag,axis=1)/base])
    return np.column_stack(parts)


def affine(x,z):
    mu,sd=x.mean(0),np.maximum(1e-8,x.std(0))
    return np.clip((x-mu)/sd,-6,6),np.clip((z-mu)/sd,-6,6)


def distances(a,c):
    return np.maximum(0,(a*a).sum(1)[:,None]+(c*c).sum(1)[None,:]-2*a@c.T)


def fit(a,k):
    pool=a[np.linspace(0,len(a)-1,min(8192,len(a)),dtype=int)]
    c=pool[np.random.default_rng(20261206+k).choice(len(pool),k,replace=False)].copy()
    for _ in range(12):
        ids=np.argmin(distances(pool,c),axis=1)
        for j in np.unique(ids):
            c[j]=pool[ids==j].mean(0)
    return c


def encode(a,c):
    d=distances(a,c)
    ids=np.argmin(d,axis=1)
    w=np.exp((d.min(1)[:,None]-d)/12.)
    return np.eye(len(c))[ids],w/w.sum(1,keepdims=True),d.min(1)


def check():
    x=np.arange(20.).reshape(5,4)
    a,z=affine(x,x+20)
    b,z2=affine(x,x+1)
    np.testing.assert_array_equal(a,b)
    np.testing.assert_array_equal(fit(a,2),fit(b,2))
    h,s,d=encode(np.array([[0.,0.],[8.,8.]]),np.array([[0.,0.],[8.,8.]]))
    np.testing.assert_array_equal(h,np.eye(2))
    np.testing.assert_allclose(s.sum(1),[1,1])
    assert not d.any() and np.all(s.diagonal()>.5) and descriptors(np.ones((1,20))).shape==(1,12)


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts, close, vol=read("H1",folder)
    j,k,have=cohort(ts,close,vol)
    lim=ts[j]+2*H1
    data=[]
    for mask in (lim<START_MONITOR,lim>=START_MONITOR):
        sel=mask&have
        i=j[sel]
        x=1e4*np.diff(np.log(close[i[:,None]+np.arange(-20,1)]),axis=1)
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0))
    (x,y,tx,_),(z,yz,tz,available)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    ax,az=np.c_[orbit_fields(x,4),clock(tx-H1)],np.c_[orbit_fields(z,4),clock(tz-H1)]
    a,b=affine(descriptors(x),descriptors(z))
    inputs={"ridge20":(x,z),"anchor11":(ax,az),"continuous23":(np.c_[ax,a],np.c_[az,b])}
    artifacts={}
    codebooks={}
    for k in (8,32,128):
        c=fit(a,k)
        ah,aso,at=encode(a,c)
        bh,bso,bt=encode(b,c)
        inputs["hard"+str(k)]=(np.c_[ax,ah],np.c_[az,bh])
        inputs["soft"+str(k)]=(np.c_[ax,aso],np.c_[az,bso])
        artifacts[str(k)]=dict(codebook_parameters=12*k,train_cells=int((ah.sum(0)>0).sum()),
            test_cells=int((bh.sum(0)>0).sum()),train_mse=float(at.mean()/12),monitor_mse=float(bt.mean()/12),
            sha256=sha256(c.tobytes()).hexdigest())
        codebooks[str(k)]=c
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
           for a,b in (("soft32","anchor11"),("soft32","continuous23"),("soft32","hard32"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    np.savez_compressed(out/"private_codebooks.npz",**codebooks)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,codebooks=artifacts,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
