"""BRAID: truncated simultaneous-channel path signatures on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "ae3b5839de7f79f61fa6d4daec9292e970b5a0ce"


def sig(step):
    a=np.zeros((len(step),3))
    b=np.zeros((len(step),3,3))
    c=np.zeros((len(step),3,3,3))
    for d in step.transpose(1,0,2):
        dd=np.einsum("ni,nj->nij",d,d)
        c+=np.einsum("nij,nk->nijk",b,d)+np.einsum("ni,njk->nijk",a,dd)*.5
        c+=np.einsum("nij,nk->nijk",dd,d)/6
        b+=np.einsum("ni,nj->nij",a,d)+dd*.5
        a+=d
    return a,b.reshape(len(step),9),c.reshape(len(step),27)


def braid(x,v,mode="full"):
    reference=np.maximum(.25,np.median(np.abs(x),axis=1))
    vdelta=np.diff(np.log(v),axis=1)
    groups=[]
    for n in (4,8,16):
        step=np.stack((np.full((len(x),n),1/n),
                       np.clip(x[:,-n:]/reference[:,None]/np.sqrt(n),-4,4),
                       np.clip(vdelta[:,-n:]/np.sqrt(n),-4,4)),axis=-1)
        if mode=="chord":
            step=step.sum(axis=1,keepdims=True)
        if mode=="reverse":
            step=step[:,::-1]
        groups.append(sig(step))
    return np.column_stack([g[i] for i in range(3) for g in groups])


def check():
    d=np.array([[[1.,0,0],[0,2.,0]]])
    a,b,c=sig(d)
    f,g,h=sig(d[:,::-1])
    np.testing.assert_array_equal(a,f)
    assert b[0,1]==2 and g[0,1]==0 and c[0,1]==1 and h[0,1]==0
    s,t,u=sig(np.array([[[2.,0,0]]]))
    assert s[0,0]==2 and t[0,0]==2 and u[0,0]==4/3
    x=np.arange(1.,21.)[None,:]
    np.testing.assert_allclose(braid(x,x),braid(3*x,11*x),rtol=0,atol=1e-12)
    z=np.column_stack((x,999*np.ones(len(x))))
    np.testing.assert_array_equal(braid(x,x),braid(z[:,:20],z[:,:20]))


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
    a,b=braid(x,v),braid(z,w)
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "braid1":(a[:,:9],b[:,:9]),
        "braid2":(a[:,:36],b[:,:36]),
        "braid3":(a,b),
        "braid3_reversed":(braid(x,v,"reverse"),braid(z,w,"reverse")),
        "orbit_braid121":(np.c_[xorb,a],np.c_[zorb,b]),
        "orbit_chord121":(np.c_[xorb,braid(x,v,"chord")],np.c_[zorb,braid(z,w,"chord")]),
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
           for a,b in (("orbit_braid121","orbit4"),("orbit_braid121","orbit_chord121"),("braid3","braid3_reversed"))}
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
