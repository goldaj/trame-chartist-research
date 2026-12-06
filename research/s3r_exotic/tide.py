"""TIDE: long regimes and UTC clock interactions on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "ce3fff5c664d71642c08e97906910ddd15eee37b"


def regimes(ts,close,volume,i):
    ri=np.arange(len(ts))
    consecutive=ri-np.maximum.accumulate(np.where(np.r_[False,np.diff(ts)==H1],0,ri))
    values=np.log(close)
    ret=np.r_[0.,1e4*np.diff(values)]
    out=[]
    for w in (24,72,168):
        ok=consecutive[i]>=w
        z=np.zeros((len(i),4))
        j=i[ok]
        k=j[:,None]+np.arange(-w,0)
        past=values[k]
        now=values[j,None]
        rank=(np.sign(now-past).sum(1))/(2*w)
        volret=np.maximum(.25,np.median(np.abs(ret[k+1]),axis=1))
        recent=np.maximum(.25,np.median(np.abs(ret[k[:,-20:]+1]),axis=1))
        v=np.maximum(1e-12,volume[k+1].mean(axis=1))
        v0=np.maximum(1e-12,volume[k[:,-20:]+1].mean(axis=1))
        z[ok]=np.c_[rank,np.log(recent/volret),np.log(v0/v),np.ones(len(j))]
        out.append(z)
    return np.column_stack(out)


def clock(t,foil=False):
    if foil:
        t=t+11*H1*((month(t).astype(int)+1)%2==0)
    h=(t//H1)%24
    day=((t//(24*H1))+3)%7
    th=2*np.pi*h/24
    td=2*np.pi*day/7
    return np.column_stack((np.sin(th),np.cos(th),np.sin(2*th),np.cos(2*th),np.sin(td),np.cos(td),day>=5))


def enrich(o,a,b):
    e=np.c_[a,b]
    return np.c_[o,e,(o[:,:,None]*e[:,None,:]).reshape(len(o),76)]


def check():
    t=np.arange(181)*H1
    close=np.arange(181.)+1
    v=close+2
    i=np.array([170,179])
    w=regimes(t,close,v,i)
    assert w.shape==(2,12) and (w[:,[3,7,11]]==1).all()
    np.testing.assert_allclose(w,regimes(t,5*close,7*v,i),atol=1e-12)
    z=close.copy();z[180]=99
    np.testing.assert_array_equal(w,regimes(t,z,v,i))
    t[165:]+=H1
    assert not regimes(t,close,v,i).any()
    assert clock(np.array([0]))[0,1]==1 and clock(np.array([0]))[0,6]==0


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
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0,regimes(ts,close,vol,i)))
    (x,y,tx,_,a),(z,yz,tz,available,b)=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    txClock,tzClock=clock(tx-H1),clock(tz-H1)
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "clock7":(txClock,tzClock),
        "orbit_clock11":(np.c_[xorb,txClock],np.c_[zorb,tzClock]),
        "orbit_regime16":(np.c_[xorb,a],np.c_[zorb,b]),
        "additive23":(np.c_[xorb,a,txClock],np.c_[zorb,b,tzClock]),
        "interactions99":(enrich(xorb,a,txClock),enrich(zorb,b,tzClock)),
        "foil99":(np.c_[np.tile(xorb,(1,24)),xorb[:,:3]],np.c_[np.tile(zorb,(1,24)),zorb[:,:3]]),
        "clockshift99":(enrich(xorb,a,clock(tx-H1,True)),enrich(zorb,b,clock(tz-H1,True))),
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
           for a,b in (("interactions99","orbit4"),("interactions99","foil99"),("interactions99","clockshift99"),("interactions99","additive23"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,coverage={"train":a[:,[3,7,11]].sum(0).astype(int).tolist(),
        "monitor":b[:,[3,7,11]].sum(0).astype(int).tolist()},train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
