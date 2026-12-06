"""RIFT: placement of closing intrahour price reversals on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "63070ec835572b349dacce9c066ec87c6b015d5b"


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


def describe(old,new):
    a,b=old.sum(1),new.sum(1)
    den=np.maximum(.25,np.abs(old).sum(1)+np.abs(new).sum(1))
    flip=np.where(a*b<0,np.sign(b),0)
    d=np.c_[np.zeros(len(new)),np.cumsum(new,axis=1)]
    rank=.5*np.sign(d[:,-1:]-d[:,:-1]).mean(1)
    return np.c_[b/den,(a-b)/den,flip,rank]


def join(clock_t,close,mt,mp,mv):
    raw=clock_t[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,raw),len(mt)-1)
    complete=np.all(mt[pos]==raw,axis=1)
    agree=np.abs(1e4*np.log(mp[pos[:,-1]]/close))<=1.
    usable=complete&agree
    c=mp[pos]
    r=1e4*np.log(c[:,1:]/c[:,:-1])
    out=[[],[],[]]
    for w in (5,10,20):
        a,b=r[:,-2*w:-w],r[:,-w:]
        move=(np.abs(a).sum(1)>np.abs(b).sum(1))[:,None]
        lo,hi=np.where(move,b,a),np.where(move,a,b)
        pairs=((a,b),(r[:,:w],r[:,w:2*w]),(lo,hi))
        for j,(g,h) in enumerate(pairs):
            out[j].append(np.where(usable[:,None],describe(g,h),0))
    return [np.c_[*a,usable] for a in out],complete,usable


def check():
    a=np.array([[-1.,-2.]])
    b=np.array([[1.,2.]])
    x=describe(a,b)
    np.testing.assert_array_equal(x,[[.5,-1.,1,.5]])
    np.testing.assert_array_equal(describe(-a,-b),-x)
    np.testing.assert_array_equal(describe(b*0,b*0),np.zeros((1,4)))
    t=np.arange(61)*60; p=100+np.arange(61)/100; size=np.arange(1.,62.)
    q=join(np.array([0]),p[59:60],t,p,size)[0][0]
    p[60]*=19;size[60]*=3
    np.testing.assert_array_equal(q,join(np.array([0]),p[59:60],t,p,size)[0][0])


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
        "ridge20":(x,z),
        "anchor8":(ax,az),
        "rift":(np.c_[ax,a],np.c_[az,b]),
        "opening":(np.c_[ax,c],np.c_[az,d]),
        "sorted_activity":(np.c_[ax,u],np.c_[az,v]),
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
                    ci95=np.quantile(boot[k],[.025,.975]).tolist(),ba_target_volume_positive=float(ba(c[available].sum(axis=0))),ba_covered=float(ba(c[tested].sum(axis=0))) if tested.any() else None)
    diffs={a+"_vs_"+b:np.quantile(boot[a]-boot[b],[.025,.975]).tolist()
           for a,b in (("rift","anchor8"),("rift","opening"),("rift","sorted_activity"))}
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
