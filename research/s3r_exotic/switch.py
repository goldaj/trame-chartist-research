"""SWITCH: class-conditional prototypes before decoder fit on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "d33ce8cfbbb2d0323730467ad5771868b8d5fdfb"


from research.s3r_exotic.tide import clock


from research.s3r_exotic.atlas import descriptors,fit,encode

EPOCH=int(np.datetime64("2018-01-01","s").astype(int))


def split(t):
    return t<EPOCH-20*H1,t>=EPOCH


def centers(a,y,k):
    return np.concatenate([fit(a[y==p],k) for p in (False,True)])


def check():
    t=np.array([EPOCH-21*H1,EPOCH-20*H1,EPOCH-H1,EPOCH])
    a,b=split(t)
    np.testing.assert_array_equal(a,[True,False,False,False])
    np.testing.assert_array_equal(b,[False,False,False,True])
    x=np.array([[0.,0.],[1,1],[9,9],[10,10]])
    c=centers(x,np.array([False,False,True,True]),1)
    np.testing.assert_array_equal(c,[[.5,.5],[9.5,9.5]])
    hard,soft,_=encode(x,c)
    np.testing.assert_array_equal(hard[:,0],[1,1,0,0])
    np.testing.assert_allclose(soft.sum(1),[1]*4)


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
    i,j=split(tx)
    assert not (i&j).any() and tx[i].max()+20*H1<tx[j].min()
    ax,az=np.c_[orbit_fields(x[j],4),clock(tx[j]-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    encoded=descriptors(x)
    mean,sd=encoded[i].mean(0),np.maximum(1e-8,encoded[i].std(0))
    xf=lambda f: np.clip((f-mean)/sd,-6,6)
    train,a,b=xf(encoded[i]),xf(encoded[j]),xf(descriptors(z))
    ybook=y[i]
    cut=dict(dictionary_n=int(i.sum()),decoder_n=int(j.sum()),excluded_n=int((~(i|j)).sum()),
             last_dictionary_label=int(tx[i].max()),first_decoder_label=int(tx[j].min()))
    rotate=ybook.copy()
    mt=month(tx[i])
    for m in np.unique(mt):
        ii=np.flatnonzero(mt==m)
        rotate[ii]=np.roll(rotate[ii],len(ii)//2)
    y=y[j]
    rate=float(y.mean())
    inputs={"ridge20":(x[j],z),"anchor8":(ax,az),"continuous20":(np.c_[ax,a],np.c_[az,b])}
    codebooks={"switch"+str(2*k):centers(train,ybook,k) for k in (1,8,32)}
    codebooks.update(unsupervised16=fit(train,16),placebo16=centers(train,rotate,8))
    artifacts={}
    for name,c in codebooks.items():
        ah,aso,at=encode(a,c)
        bh,bso,bt=encode(b,c)
        inputs[name]=(np.c_[ax,aso],np.c_[az,bso])
        artifacts[name]=dict(codebook_parameters=int(c.size),decoder_cells=int((ah.sum(0)>0).sum()),
            test_cells=int((bh.sum(0)>0).sum()),decoder_mse=float(at.mean()/12),monitor_mse=float(bt.mean()/12),
            sha256=sha256(c.tobytes()).hexdigest())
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
           for a,b in (("switch16","anchor8"),("switch16","unsupervised16"),("switch16","placebo16"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    np.savez_compressed(out/"private_codebooks.npz",**codebooks)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,cutoffs=cut,codebooks=artifacts,train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
