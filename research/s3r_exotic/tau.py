"""TAU: one token on three causal clocks on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "7f22487d1eed92448477cbf6054c378805474621"


from research.s3r_exotic.tide import clock


def tau(x,v,name):
    n=len(x)
    zero=np.zeros((n,1))
    volume=np.c_[zero,np.cumsum(v,axis=1)]
    volume=volume/volume[:,-1:]
    price=np.c_[zero,np.cumsum(x,axis=1)]/np.maximum(.25,np.abs(x).sum(axis=1,keepdims=True))
    physical=np.broadcast_to(np.linspace(0,1,21),price.shape)
    if name=="physical":
        h=physical
    elif name=="volume":
        h=volume
    elif name=="variation":
        h=np.c_[zero,np.cumsum(np.abs(x)+.25,axis=1)]
        h=h/h[:,-1:]
    else:
        raise ValueError(name)
    assert np.all(np.diff(h,axis=1)>0)
    k=[]
    for q in np.linspace(0,1,5):
        i=np.clip((h<q).sum(axis=1)-1,0,19)
        j=np.arange(n)
        f=(q-h[j,i])/(h[j,i+1]-h[j,i])
        k.append(np.column_stack([p[j,i]+f*(p[j,i+1]-p[j,i]) for p in (price,physical,volume)]))
    return np.diff(np.stack(k,axis=1),axis=1).reshape(n,12)


def check():
    x=np.ones((1,20))
    v=x.copy()
    p=tau(x,v,"physical")
    for mode in ("volume","variation"):
        np.testing.assert_allclose(tau(x,v,mode),p)
    v[0,1]=7
    a=tau(x,v,"volume")
    np.testing.assert_allclose(a,tau(x,9*v,"volume"),rtol=0,atol=1e-12)
    np.testing.assert_allclose(a.reshape(1,4,3).sum(1)[0],[1,1,1])
    v[0,1]=1;v[0,-2]=7
    assert not np.allclose(a,tau(x,v,"volume"))
    np.testing.assert_array_equal(p,tau(np.c_[x,np.ones(1)*99][:,:20],x,"physical"))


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
        data.append((x,vol[i[:,None]+np.arange(-19,1)],close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0))
    (x,v,y,tx,_),(z,w,yz,tz,available)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    a,b=np.c_[xorb,clock(tx-H1)],np.c_[zorb,clock(tz-H1)]
    px,pz=tau(x,v,"physical"),tau(z,w,"physical")
    rx,rz=tau(x,v,"variation"),tau(z,w,"variation")
    vx,vz=tau(x,v,"volume"),tau(z,w,"volume")
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "anchor11":(a,b),
        "physical23":(np.c_[a,px],np.c_[b,pz]),
        "variation23":(np.c_[a,rx],np.c_[b,rz]),
        "volume23":(np.c_[a,vx],np.c_[b,vz]),
        "adaptive35":(np.c_[a,rx,vx],np.c_[b,rz,vz]),
    }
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
           for a,b in (("variation23","anchor11"),("variation23","physical23"),("volume23","physical23"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
