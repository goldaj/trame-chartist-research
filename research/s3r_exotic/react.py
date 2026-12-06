"""REACT: state-gated directional decoders on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "f46d660f065a97368035093e74a3e9d974c3e969"


from research.s3r_exotic.tide import clock


def ratio(x):
    return np.log(np.maximum(.25,np.abs(x[:,-6:]).mean(axis=1))/np.maximum(.25,np.abs(x[:,:14]).mean(axis=1)))


def states(train,test,k):
    cut=np.quantile(train,np.arange(1,k)/k)
    return np.searchsorted(cut,train,side="right"),np.searchsorted(cut,test,side="right"),cut


def fit(a,b,y,u,v,k,global_p):
    p=global_p.copy()
    stats=[]
    for i in range(k):
        m,n=u==i,v==i
        count=int(m.sum())
        lam=count/(count+1024)
        if count and n.any():
            p[n]=(1-lam)*p[n]+lam*ridge(a[m],b[n],y[m])
        stats.append(dict(n_train=count,n_monitor=int(n.sum()),weight=lam))
    assert np.all((0<=p)&(p<=1))
    return p,stats


def check():
    x=np.arange(20.)[None,:]
    np.testing.assert_array_equal(ratio(x),ratio(np.c_[x,np.ones(1)*99][:,:20]))
    a,b,c=states(np.array([0.,2.]),np.array([.99,1.,1.01]),2)
    np.testing.assert_array_equal(b,[0,1,1])
    q=np.array([.6,.4])
    p,stats=fit(np.ones((2,1)),np.ones((2,1)),np.array([1.,1.]),np.array([0,0]),np.array([0,1]),2,q)
    assert p[0]>q[0] and p[1]==q[1] and stats[1]["weight"]==0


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
    a,b=np.c_[orbit_fields(x,4),clock(tx-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    r,s=ratio(x),ratio(z)
    global_p=ridge(a,b,y)
    pred=dict(constant=np.full(len(z),rate),ridge20=ridge(x,z,y),anchor8=global_p,
              continuous9=ridge(np.c_[a,r],np.c_[b,s],y))
    state_stats={}
    for k in (2,4,8):
        u,v,cut=states(r,s,k)
        pred["react"+str(k)],stats=fit(a,b,y,u,v,k,global_p)
        state_stats[str(k)]=dict(cuts=cut.tolist(),states=stats)
        if k==4:
            pred["additive4"]=ridge(np.c_[a,np.eye(k)[u]],np.c_[b,np.eye(k)[v]],y)
            foil=u.copy()
            months=month(tx)
            for m in np.unique(months):
                ix=np.flatnonzero(months==m)
                foil[ix]=np.roll(foil[ix],len(ix)//2)
            pred["placebo4"],_=fit(a,b,y,foil,v,k,global_p)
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
           for a,b in (("react4","anchor8"),("react4","additive4"),("react4","placebo4"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           predictions_content_sha256=h.hexdigest(),state_stats=state_stats)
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
