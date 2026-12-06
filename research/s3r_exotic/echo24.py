"""ECHO24: as-of analogues at the same hour on past days on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "591e20252301c82aaae74974c230a527d6ec5e7c"


from research.s3r_exotic.tide import clock
DAY=24*H1


def analogues(t,shape,past_t,past_shapes,past_y,shift=0):
    lag=np.arange(1,29)*DAY+shift*H1
    wanted=t[:,None]-lag
    i=np.minimum(np.searchsorted(past_t,wanted),len(past_t)-1)
    valid=(past_t[i]==wanted)&(past_t[i]+H1<t[:,None])
    distance=np.sum((shape[:,None,:]-past_shapes[i])**2,axis=2)
    through=np.where(valid,distance,np.inf)
    order=np.argsort(through,axis=1,kind="stable")[:,:7]
    n=lambda v: np.take_along_axis(v,order,axis=1)
    active=n(valid)
    d=np.where(active,n(distance),0)
    y=n(past_y[i])&active
    days=np.where(active,n(np.broadcast_to(lag/24/H1/28,wanted.shape)),0)
    out=[]
    for k in (1,3,7):
        have=active[:,:k].sum(1)
        den=np.maximum(1,have)
        out.extend((have/k,y[:,:k].sum(1)/den,d[:,:k].sum(1)/den,days[:,:k].sum(1)/den))
    return np.column_stack(out),valid.sum(1)


def check():
    t=np.array([0,DAY,2*DAY,3*DAY,4*DAY])
    shape=np.array([[1.,0.],[0,0],[1,0],[0,0],[1,0]])
    y=np.array([True,False,True,False,False])
    tok,num=analogues(t[2:3],shape[2:3],t,shape,y)
    assert num.item()==2 and tok[0,1]==1 and tok[0,2]==0
    y[2:]=True;shape[3:]=9
    np.testing.assert_array_equal(tok,analogues(t[2:3],shape[2:3],t,shape,y)[0])
    assert not analogues(t[2:3],shape[2:3],t,shape,y,12)[0].any()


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
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    ax,az=np.c_[xorb,clock(tx-H1)[:,:4]],np.c_[zorb,clock(tz-H1)[:,:4]]
    # Store only origins with an observed close-to-close next-hour label.
    # Label at t in arrays is observable one hour after the query origin time.
    all_t=np.r_[tx,tz]-H1
    all_orb=np.r_[xorb,zorb]
    all_y=np.r_[y,yz]
    a,at=analogues(tx-H1,xorb,all_t,all_orb,all_y)
    b,bt=analogues(tz-H1,zorb,all_t,all_orb,all_y)
    c,ct=analogues(tx-H1,xorb,all_t,all_orb,all_y,12)
    d,dt=analogues(tz-H1,zorb,all_t,all_orb,all_y,12)
    coverage={key:dict(n_nonempty=int((v>0).sum()),mean_available=float(v.mean()))
              for key,v in (("train",at),("monitor",bt),("train_shift",ct),("monitor_shift",dt))}
    inputs={
        "ridge20":(x,z),
        "anchor8":(ax,az),
        "same_hour1":(np.c_[ax,a[:,:4]],np.c_[az,b[:,:4]]),
        "same_hour7":(np.c_[ax,a],np.c_[az,b]),
        "shift_halfday7":(np.c_[ax,c],np.c_[az,d]),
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
           for a,b in (("same_hour7","anchor8"),("same_hour7","shift_halfday7"),("same_hour1","anchor8"))}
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
