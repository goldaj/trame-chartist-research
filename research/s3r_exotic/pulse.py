"""PULSE event-clock grammar and chronological ablations on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "dee8e3153e684de1b159ed7d81728e9dad766a2d"


def tokens(x,v,reverse=False):
    windows=np.lib.stride_tricks.sliding_window_view
    shock=np.abs(x[:,8:])>=np.maximum(.25,np.median(np.abs(windows(x,8,axis=1)[:,:12]),axis=2))
    liquid=v[:,8:]>=np.median(windows(v,8,axis=1)[:,:12],axis=2)
    result=[]
    for mask in (shock,shock&liquid,~shock&liquid,np.ones_like(shock)):
        stamps=np.sort(np.where(mask,np.arange(12),-1),axis=1)[:,::-1][:,:4]
        flags=stamps>=0
        marks=np.sign(np.take_along_axis(x[:,8:],np.maximum(stamps,0),axis=1))*flags
        if reverse:
            ix=(flags.sum(axis=1)[:,None]-1)-np.arange(4)
            marks=np.take_along_axis(marks,np.maximum(ix,0),axis=1)*flags
        age=np.where(flags,(11-stamps)/11.,0.)
        result.append(np.stack((flags,marks,age),axis=2).reshape(len(x),12))
    return np.column_stack(result)


def check():
    x=np.zeros((2,20))
    x[1,-1]=2
    x[1,-3]=-3
    v=np.ones_like(x)
    a=tokens(x,v)
    assert not a[0,:24].any()
    np.testing.assert_array_equal(a[1,:6],[1,1,0,1,-1,2./11])
    np.testing.assert_array_equal(tokens(x,v,True)[1,:6],[1,-1,0,1,1,2./11])
    np.testing.assert_array_equal(a,tokens(2*x,17*v))
    xp=np.column_stack((x,[20,-30]))
    vp=np.column_stack((v,[2,100]))
    np.testing.assert_array_equal(a,tokens(xp[:,:20],vp[:,:20]))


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
    (x,v,y,_,_),(z,w,yz,tz,available)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    a,b=tokens(x,v),tokens(z,w)
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "pulse3":(a[:,12:15],b[:,12:15]),
        "pulse24":(a[:,:24],b[:,:24]),
        "pulse36":(a[:,:36],b[:,:36]),
        "clock12":(a[:,36:],b[:,36:]),
        "reversed36":(tokens(x,v,True)[:,:36],tokens(z,w,True)[:,:36]),
        "orbit_pulse40":(np.c_[xorb,a[:,:36]],np.c_[zorb,b[:,:36]]),
        "foil40":(np.tile(xorb,(1,10)),np.tile(zorb,(1,10))),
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
           for a,b in (("orbit_pulse40","orbit4"),("orbit_pulse40","foil40"),("pulse36","reversed36"))}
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
