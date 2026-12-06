"""PHASE: spectral phase versus energy on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "90efa8bca609b5602f5863656120c34e5b6da6a9"


from research.s3r_exotic.tide import clock
FREQ=np.array([1,2,4,8])


def band(x):
    return np.fft.rfft((x-x.mean(axis=1,keepdims=True))/np.maximum(.25,x.std(axis=1,keepdims=True)),axis=1)[:,FREQ]/np.sqrt(x.shape[1])


def phase(ts,close,i):
    ri=np.arange(len(ts))
    consecutive=ri-np.maximum.accumulate(np.where(np.r_[False,np.diff(ts)==H1],0,ri))
    ret=np.r_[0.,1e4*np.diff(np.log(close))]
    data=[[],[],[]]
    for w in (32,128):
        mask=consecutive[i]>=w
        z=np.zeros((len(i),4),dtype=np.complex128)
        z[mask]=band(ret[i[mask,None]+np.arange(1-w,1)])
        h=(ts[i]+H1)//H1
        shifts=((h*1103515245+12345)%2**31)%w
        zz=z*np.exp(-2j*np.pi*shifts[:,None]*FREQ[None,:]/w)
        pairs=lambda a: np.stack((a.real,a.imag),axis=-1).reshape(len(i),8)
        for k,r in enumerate((pairs(z),np.repeat(np.abs(z)/np.sqrt(2),2,axis=1),pairs(zz))):
            data[k].append(np.c_[r,mask])
    return [np.column_stack(parts) for parts in data]


def check():
    x=np.sin(2*np.pi*np.arange(32)*2/32)[None,:]
    d=band(x)
    q=band(np.roll(x,3,axis=1))
    assert np.argmax(np.abs(d[0]))==1 and not np.allclose(d,q)
    np.testing.assert_allclose(np.abs(d),np.abs(q),rtol=0,atol=1e-12)
    ts=np.arange(130)*H1
    prices=np.arange(130.)+1
    j=np.array([128])
    p=phase(ts,prices,j)
    prices[-1]*=17
    np.testing.assert_array_equal(p[0],phase(ts,prices,j)[0])
    ts[105:]+=H1
    assert not phase(ts,prices,j)[0].any()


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
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0,phase(ts,close,i)))
    (x,y,tx,_,a),(z,yz,tz,available,b)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    ax,az=np.c_[orbit_fields(x,4),clock(tx-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    inputs={
        "ridge20":(x,z),
        "anchor8":(ax,az),
        "phase26":(np.c_[ax,a[0]],np.c_[az,b[0]]),
        "energy26":(np.c_[ax,a[1]],np.c_[az,b[1]]),
        "rotated26":(np.c_[ax,a[2]],np.c_[az,b[2]]),
    }
    coverage={"train":a[0][:,[8,17]].sum(0).astype(int).tolist(),
              "monitor":b[0][:,[8,17]].sum(0).astype(int).tolist()}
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
           for a,b in (("phase26","anchor8"),("phase26","energy26"),("phase26","rotated26"))}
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
