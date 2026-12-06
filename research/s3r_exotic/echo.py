"""ECHO: strictly chronological residual tokens on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "783a69d76807efbf0fc824c43da3f9c9ba3c492e"


from numpy.lib.stride_tricks import sliding_window_view as windows

WARM=6000


def fit_before(x,r,t,start):
    permitted=np.searchsorted(t,start-21*H1,side="left")
    assert permitted>4 and t[permitted-1]<start-21*H1
    x=x[:permitted,-4:]
    mu=x.mean(axis=0)
    sd=np.maximum(x.std(axis=0),1)
    z=np.c_[np.ones(permitted),(x-mu)/sd]
    coef=np.linalg.solve(z.T@z/permitted+np.diag([0]+[.1]*4),z.T@r[:permitted]/permitted)
    slope=coef[1:]/sd
    return coef[0]-mu@slope,slope,permitted


def residual(x,beta,gain,reverse=False):
    return x[:,4:] - (beta+windows(x,4,axis=1)[:,:16]@(gain[::-1] if reverse else gain))


def fields(x):
    out=[]
    for w in (1,4,8,16):
        z=x[:,-w:]
        mag=np.abs(z).mean(axis=1)
        out.extend((z.mean(axis=1),mag,np.sign(z).mean(axis=1),z[:,-1]/np.maximum(.25,mag)))
    return np.column_stack(out)


def check():
    x=np.arange(20.)[None,:]
    np.testing.assert_array_equal(residual(x,1,np.array([0.,0.,0.,1.])),np.zeros((1,16)))
    t=H1*np.arange(100)
    z=np.arange(2000.).reshape(100,20)
    r=np.arange(100.)
    a,b,end=fit_before(z,r,t,t[70])
    assert end==49
    r[49:]*=50
    z[49:]*=2
    aa,bb,_=fit_before(z,r,t,t[70])
    assert a==aa
    np.testing.assert_array_equal(b,bb)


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
    (x,r,tx,_),(z,rz,tz,available)=data
    y,yz=r>0,rz>0
    assert (len(y),len(yz))==(60779,17520)
    e,er=[],[]
    folds=[]
    for i in range(WARM,len(x),WARM):
        lo,coef,n=fit_before(x,r,tx,tx[i])
        slab=x[i:i+WARM]
        e.append(residual(slab,lo,coef))
        er.append(residual(slab,lo,coef,True))
        folds.append(dict(first_label_ts=int(tx[i]),ar_latest_label_ts=int(tx[n-1]),n=int(n)))
    lo,coef,n=fit_before(x,r,tx,tz[0])
    folds.append(dict(first_label_ts=int(tz[0]),ar_latest_label_ts=int(tx[n-1]),n=int(n)))
    a,b=fields(np.concatenate(e)),fields(residual(z,lo,coef))
    ar,br=fields(np.concatenate(er)),fields(residual(z,lo,coef,True))
    x,y=x[WARM:],y[WARM:]
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    rx,rz=fields(x[:,4:]),fields(z[:,4:])
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "raw16":(rx,rz),
        "echo16":(a,b),
        "raw20":(np.c_[xorb,rx],np.c_[zorb,rz]),
        "echo20":(np.c_[xorb,a],np.c_[zorb,b]),
        "echo20_reversed":(np.c_[xorb,ar],np.c_[zorb,br]),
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
           for a,b in (("echo20","orbit4"),("echo20","raw20"),("echo16","raw16"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,folds=folds,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
