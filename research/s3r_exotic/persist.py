"""Finite 0D persistence and chronological ablations on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "1ed10d2a75522341cfbf6433245f31ca1ed0e1f4"


def bars(path):
    n=len(path)
    rank=sorted(range(n),key=lambda i:(path[i],i))
    parent=[-1]*n
    result=[]
    def find(j):
        while parent[j]!=j:
            parent[j]=parent[parent[j]]
            j=parent[j]
        return j
    for i in rank:
        parent[i]=i
        for j in (i-1,i+1):
            if 0<=j<n and parent[j]>=0:
                a,b=find(i),find(j)
                if a==b:
                    continue
                elder,other=sorted((a,b),key=lambda k:(path[k],k))
                parent[other]=elder
                if path[i]>path[other]:
                    result.append((path[i]-path[other],other,i))
    return sorted(result,reverse=True)


def persist_fields(x):
    path=np.r_[0.,np.cumsum(x)]
    scale=max(.25,float(np.median(np.abs(x))))
    amps=np.zeros(6)
    age=np.zeros(6)
    for k, view in enumerate((path,-path)):
        for j,(value,_,end) in enumerate(bars(view)[:3]):
            amps[3*k+j]=value/scale
            age[3*k+j]=end/len(x)
    return np.r_[amps,age]


def centroid(x):
    sq=x*x
    energy=sq.sum(axis=-1)
    return np.divide(sq @ (np.arange(1,x.shape[-1]+1)/x.shape[-1]-.5),
                     energy,out=np.zeros_like(energy),where=energy>0)


def check():
    a,b=np.diff([[0,1,0,1,0,2,0,3,4],[0,1,0,2,0,1,0,3,4]],axis=1).astype(float)
    fa,fb=persist_fields(a),persist_fields(b)
    np.testing.assert_array_equal(fa[:6],fb[:6])
    assert not np.array_equal(fa[6:],fb[6:])
    np.testing.assert_allclose((centroid(np.stack((a,b)))+.5)*8,[125/22,113/22])
    for x in (np.ones(20),-np.ones(20),np.zeros(20)):
        assert not persist_fields(x).any()
    y=np.r_[a,b]
    rolling=lambda u:np.array([persist_fields(u[:k]) for k in range(1,len(a)+1)])
    np.testing.assert_array_equal(rolling(y),rolling(np.r_[a,-10*b]))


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
    (x,y,_,_),(z,yz,tz,available)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    a,b=np.array([persist_fields(u) for u in x]),np.array([persist_fields(u) for u in z])
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "energy1":(centroid(x)[:,None],centroid(z)[:,None]),
        "orbit_energy5":(np.c_[xorb,centroid(x)],np.c_[zorb,centroid(z)]),
        "persist6":(a[:,:6],b[:,:6]),
        "age6":(a[:,6:],b[:,6:]),
        "persist12":(a,b),
        "persist16":(np.c_[xorb,a],np.c_[zorb,b]),
        "foil16":(np.tile(xorb,(1,4)),np.tile(zorb,(1,4))),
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
           for a,b in (("persist16","orbit4"),("persist16","foil16"),("persist12","persist6"))}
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
