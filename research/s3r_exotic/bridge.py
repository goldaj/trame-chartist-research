"""BRIDGE: same-cohort ridge comparison of historic grammars on the causal H1 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, month, confusion, ba
from research.s3r_exotic.orbit import fields as orbit_fields, ridge

PROTOCOL = "cc8ed1ccb429f8fe8b138b692c57c8e2df0854f5"


from research.s3r_btc.run import descriptors, encode_ordinal, signed_uniform_grammar, fit_signed_quantile_grammar
from research.s3r_ratios.features import causal_fields, train_scale, FIXED


def terminal(x,size=512):
    return np.concatenate([descriptors(x[i:i+size])[0][:,-1].copy() for i in range(0,len(x),size)])


def check():
    x=np.arange(1.,61.).reshape(3,20)
    np.testing.assert_array_equal(terminal(x,1),terminal(x,3))
    floor,ref=train_scale(x)
    a,c,_=causal_fields(x,floor,ref)
    xx=x.copy()
    xx[1:,19]*=5
    b,d,_=causal_fields(xx,floor,ref)
    np.testing.assert_array_equal(a[:,:19],b[:,:19])
    np.testing.assert_array_equal(c[:,:19],d[:,:19])
    assert terminal(x).shape==(3,96)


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
    g=signed_uniform_grammar()
    q=fit_signed_quantile_grammar(x.ravel().tolist())
    floor,ref=train_scale(x)
    ax,cx,_=causal_fields(x,floor,ref)
    az,cz,_=causal_fields(z,floor,ref)
    qr=fit_signed_quantile_grammar(ax.ravel().tolist())
    xg,zg=encode_ordinal(x,g),encode_ordinal(z,g)
    inputs={
        "ridge20":(x,z),
        "orbit4":(xorb,zorb),
        "g1":(xg,zg),
        "g2":(encode_ordinal(x,q),encode_ordinal(z,q)),
        "cx96_terminal":(np.c_[x,terminal(x)],np.c_[z,terminal(z)]),
        "relative_g1":(np.c_[encode_ordinal(ax,FIXED),cx[:,-1]],np.c_[encode_ordinal(az,FIXED),cz[:,-1]]),
        "relative_g2":(np.c_[encode_ordinal(ax,qr),cx[:,-1]],np.c_[encode_ordinal(az,qr),cz[:,-1]]),
        "g1_orbit24":(np.c_[xg,xorb],np.c_[zg,zorb]),
        "foil24":(np.tile(xorb,(1,6)),np.tile(zorb,(1,6))),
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
           for a,b in (("g1_orbit24","g1"),("g1_orbit24","orbit4"),("g1_orbit24","foil24"),("cx96_terminal","orbit4"),("relative_g1","orbit4"),("relative_g2","orbit4"))}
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
