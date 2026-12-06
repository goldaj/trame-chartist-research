"""MINUTE-WORD: causal intrahour joins and order ablation on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "390b4e05db37438e16f267106c0b9eaced87820b"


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


def join(clock,close,mt,mp,mv):
    raw=clock[:,None]+60*np.arange(60)
    pos=np.minimum(np.searchsorted(mt,raw),len(mt)-1)
    complete=np.all(mt[pos]==raw,axis=1)
    agree=np.abs(1e4*np.log(mp[pos[:,-1]]/close))<=1.
    usable=complete&agree
    c,v=mp[pos],mv[pos]
    r=np.c_[np.zeros(len(c)),1e4*np.log(c[:,1:]/c[:,:-1])]
    ra=np.abs(r)
    amp=np.maximum(.25,ra.sum(axis=1))[:,None]
    vol=np.maximum(1e-12,v.sum(axis=1))[:,None]
    band=lambda data:data.reshape(len(data),6,10).sum(axis=2)
    s=np.stack((band(r)/amp,band(ra)/amp,band(v)/vol,band(v>0)/10),axis=2)
    s=np.where(usable[:,None,None],s,0.)
    arrange=np.argsort(s[:,:,1],axis=1,kind="stable")
    control=np.take_along_axis(s,arrange[:,:,None],axis=1)
    return np.c_[s.reshape(len(s),24),usable],np.c_[control.reshape(len(s),24),usable],complete,usable


def check():
    t=np.arange(61)*60
    close=100+np.arange(61)/100
    v=1+np.arange(61.)
    def token(t,p,v,h):
        return join(np.array([0]),np.array([h]),t,p,v)
    a,aa,c,g=token(t,close,v,close[59])
    assert c.item() and g.item() and a[0,-1]==1
    z,zs,_,_=token(t,close*3,v*7,close[59]*3)
    np.testing.assert_allclose(z,a,atol=1e-11,rtol=0)
    np.testing.assert_allclose(zs,aa,atol=1e-11,rtol=0)
    altered=close.copy();altered[-1]=123
    np.testing.assert_array_equal(token(t,altered,v,close[59])[0],a)
    assert not token(t,close,v,200)[0].any()
    assert not token(t[1:],close[1:],v[1:],close[59])[0].any()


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
    (x,y,_,_,(a,c,full,trained)),(z,yz,tz,available,(b,d,full_t,tested))=data
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    xorb,zorb=orbit_fields(x,4),orbit_fields(z,4)
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "minute25":(a,b),
        "orbit_minute29":(np.c_[xorb,a],np.c_[zorb,b]),
        "orbit_sorted29":(np.c_[xorb,c],np.c_[zorb,d]),
        "foil29":(np.c_[np.tile(xorb,(1,7)),np.zeros(len(x))],np.c_[np.tile(zorb,(1,7)),np.zeros(len(z))]),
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
           for a,b in (("orbit_minute29","orbit4"),("orbit_minute29","orbit_sorted29"),("orbit_minute29","foil29"))}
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
