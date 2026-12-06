"""MOSAIC ternary words with hierarchical backoff on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "31317e6a179b3b4fc252397274977399fb30fe3f"


def ternary(x,t):
    return np.where(x < -t,0,np.where(x > t,2,1))


def words(x):
    rang=ternary(orbit_fields(x,4),1/3)
    scale=np.maximum(.25,np.median(np.abs(x),axis=1))
    impulse=np.column_stack([x[:,-n:].sum(axis=1)/scale/np.sqrt(n) for n in (1,2,4,8,16)])
    return np.column_stack((rang,ternary(impulse,1)))


def mosaic(train,y,val,depth,prior):
    tr=np.zeros(len(train),dtype=int)
    te=np.zeros(len(val),dtype=int)
    table=np.array([prior])
    used=[]
    for d in range(depth):
        tr=3*tr+train[:,d]
        te=3*te+val[:,d]
        n=np.bincount(tr,minlength=3**(d+1))
        wins=np.bincount(tr,weights=y,minlength=len(n))
        table=(wins+32*np.repeat(table,3))/(n+32)
        used.append(int((n>0).sum()))
    return table[te],dict(occupied=used,nominal=len(n),rare_share=float(np.mean(n[te]<32)),
                           unseen_share=float(np.mean(n[te]==0)))


def check():
    tr=np.array([[0,0],[0,0],[0,2],[0,2],[1,1],[1,1]])
    y=np.array([1,1,1,1,0,0],dtype=bool)
    pa,_=mosaic(tr,y,np.array([[0,1],[2,1]]),2,.5)
    assert pa[0]==20/36 and pa[1]==.5
    x=np.arange(1.,21.)[None,:]
    np.testing.assert_array_equal(words(x),words(2*x))
    assert np.all(words(x)[0,:4]==2)
    a=np.concatenate((x,np.array([[999.]])),axis=1)
    np.testing.assert_array_equal(words(a[:,:20]),words(x))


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
    a,b=words(x),words(z)
    rotated=a.copy()
    mt=month(tx)
    for k in np.unique(mt):
        ii=np.flatnonzero(mt==k)
        rotated[ii]=np.roll(rotated[ii],len(ii)//2,axis=0)
    pred=dict(constant=np.full(len(z),rate),ridge20=ridge(x,z,y),orbit4=ridge(xorb,zorb,y),
              ridge9symbols=ridge(a,b,y))
    ctx={}
    for d in (1,4,6,9):
        key="mosaic"+str(d)
        pred[key],ctx[key]=mosaic(a,y,b,d,rate)
    pred["placebo9"],ctx["placebo9"]=mosaic(rotated,y,b,9,rate)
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
           for a,b in (("mosaic9","orbit4"),("mosaic9","mosaic4"),("mosaic9","ridge9symbols"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           predictions_content_sha256=h.hexdigest(),context_counts=ctx)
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
