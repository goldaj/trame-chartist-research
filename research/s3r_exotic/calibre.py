"""CALIBRE: information-matched linear probability and logit decoders on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "564d9b21e7b24b41549ccf06a76b7841694c25ee"


from hashlib import sha1


def validate_minute_sources(folder,manifest):
    raw=json.loads(manifest.read_text())
    assert raw["commit"]=="b57f460fab1afb82705eb813cee2ef4afb1f6848"
    relevant={Path(item["relative_path"]).name:item for item in raw["files"]
              if item["interval_seconds"]==60 and item["year"]<=2021}
    result={}
    for path in files(folder,"M1"):
        data=path.read_bytes()
        expected=relevant[path.name]
        assert len(data)==expected["size_bytes"]
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==expected["git_blob_sha1"]
        result[path.name]=sha256(data).hexdigest()
    assert len(result)==10
    return result


from research.s3r_exotic.tide import clock


from research.s3r_exotic.rift import join


def logistic(x,z,y,balance=False):
    prior=y.mean()
    mu,sd=x.mean(0),np.maximum(1,x.std(0))
    a=np.c_[np.ones(len(x)),(x-mu)/sd]
    b=np.c_[np.ones(len(z)),(z-mu)/sd]
    weight=np.where(y,.5/prior,.5/(1-prior)) if balance else np.ones(len(a))
    penalty=np.r_[0,np.full(a.shape[1]-1,.025)]
    beta=np.zeros(a.shape[1])
    sigmoid=lambda f:1/(1+np.exp(-np.clip(f,-50,50)))
    for _ in range(12):
        p=sigmoid(a@beta)
        grad=a.T@(weight*(p-y))/len(y)+penalty*beta
        curvature=weight*p*(1-p)
        hess=(a.T*curvature)@a/len(y)+np.diag(penalty)
        beta-=np.linalg.solve(hess,grad)
    logits=b@beta+(np.log(prior/(1-prior)) if balance else 0)
    pred=sigmoid(logits)
    assert np.isfinite(pred).all() and np.all((0<=pred)&(pred<=1))
    return pred


def check():
    x=np.zeros((20,4))
    y=np.arange(20)<13
    for b in (False,True):
        np.testing.assert_allclose(logistic(x,x,y,b),np.full(20,.65),rtol=0,atol=1e-12)


def run(folder,out,manifest):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    minute_hashes=validate_minute_sources(folder,manifest)
    ts, close, vol=read("H1",folder)
    mt,mp,mv=read("M1",folder)
    j,k,have=cohort(ts,close,vol)
    lim=ts[j]+2*H1
    data=[]
    for mask in (lim<START_MONITOR,lim>=START_MONITOR):
        sel=mask&have
        i=j[sel]
        x=1e4*np.diff(np.log(close[i[:,None]+np.arange(-20,1)]),axis=1)
        data.append((x,close[k[sel]]>close[i],lim[sel],vol[k[sel]]>0,join(ts[i],close[i],mt,mp,mv)))
    (x,y,tx,_,((a,c,u),full,trained)),(z,yz,tz,available,((b,d,v),full_t,tested))=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    ax,az=np.c_[orbit_fields(x,4),clock(tx-H1)[:,:4]],np.c_[orbit_fields(z,4),clock(tz-H1)[:,:4]]
    inputs={
        "anchor":(ax,az),
        "rift":(np.c_[ax,a],np.c_[az,b]),
        "sorted":(np.c_[ax,u],np.c_[az,v]),
    }
    pred={"constant":np.full(len(z),rate)}
    for k,(g,h) in inputs.items():
        pred[k+"_ridge"]=ridge(g,h,y)
        pred[k+"_log"]=logistic(g,h,y)
        pred[k+"_balanced"]=logistic(g,h,y,True)
    um,g=np.unique(month(tz),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(um),size=(2000,len(um)))
    agg,boot={},{}
    for k,p in pred.items():
        c=confusion(yz,p,rate)
        block=np.array([c[g==i].sum(axis=0) for i in range(len(um))])
        boot[k]=ba(block[draws].sum(axis=1))
        agg[k]=dict(ba=float(ba(c.sum(axis=0))),up_share=float((p>rate).mean()),brier=float(np.mean((p-yz)**2)),
                    ci95=np.quantile(boot[k],[.025,.975]).tolist(),ba_target_volume_positive=float(ba(c[available].sum(axis=0))),ba_covered=float(ba(c[tested].sum(axis=0))) if tested.any() else None)
    diffs={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist()
           for a,b in (("rift_balanced","rift_ridge"),("rift_balanced","anchor_balanced"),("rift_balanced","sorted_balanced"))}
    p={"label_ts":tz,"y":yz,**pred}
    h=sha256()
    for k,v in p.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**p)
    r=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(um),scores=agg,
           deltas_ci95=diffs,minute_source_sha256=minute_hashes,coverage=dict(train_complete=int(full.sum()),
        train_joined=int(trained.sum()),monitor_complete=int(full_t.sum()),monitor_joined=int(tested.sum())),train_prior=rate,numpy=np.__version__,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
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
    p.add_argument("--manifest",type=Path,default=Path("research/data/reference/bitstamp_source_manifest.json"))
    args=p.parse_args()
    run(args.data,args.out,args.manifest)
