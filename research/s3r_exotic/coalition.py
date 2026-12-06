"""COALITION: fixed-weight aggregation of four aligned causal decoders."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import month,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="bc4a9bda5ee3fbca6265a05c2bb5448118373849"
SLOTS=((54,"cut","cut"),(31,"whole","sorted"),(68,"cairn_scaled","cairn_control"),(107,"check","reverse"))
CONTROLS=("cut","control","halfcut")


def decode(signal,controls,prior):
    cut,pivot,cairn,lattice=signal.T
    count=(signal>prior[:,None]).sum(1)
    vote=np.where(count==2,cut>prior,count>2)
    return dict(cut=cut,pivot=pivot,cairn=cairn,lattice=lattice,
                mean=signal.mean(1),control=controls.mean(1),halfcut=.5*cut+.5*signal[:,1:].mean(1),
                lean=.5*(cut+pivot)),vote


def check():
    x=np.array([[.4,.8,.8,.4],[.6,.4,.4,.6],[.6,.6,.8,.4]])
    p=np.full(3,.5)
    a,v=decode(x,x,p)
    np.testing.assert_array_equal(v,[False,True,True])
    np.testing.assert_allclose(a["control"],a["mean"])
    np.testing.assert_allclose(a["lean"],[.6,.5,.6])


def run(root,out):
    check()
    seed,_=record(root,54)
    t,y,prior=(seed[k] for k in ("t","y","prior"))
    assert len(y)==43800 and np.all(t[:-1]<t[1:])
    a=[];b=[];hashes={}
    for n,main,control in SLOTS:
        p,h=record(root,n)
        hashes[str(n)]=h
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(p[k],seed[k])
        a.append(p[main]);b.append(p[control])
    signal=np.column_stack(a);ctrl=np.column_stack(b)
    pp,vote=decode(signal,ctrl,prior)
    names=list(pp)+["vote"]
    probs=np.column_stack([pp[k] for k in pp])
    calls=np.column_stack((probs>prior[:,None],vote))
    cr=confusion(y,calls[:,0].astype(float),.5)
    assert np.array_equal(cr,confusion(y,pp["cut"],prior))
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert set(yr)==set(range(2017,2022))
    uu=np.unique(month(t))
    groups=month(t)
    conf={k:confusion(y,calls[:,i].astype(float),.5) for i,k in enumerate(names)}
    overall={}
    boot={}
    draws=np.random.default_rng(20261206).integers(len(uu),size=(2000,len(uu)))
    for k,c in conf.items():
        bymonth=np.array([c[groups==m].sum(0) for m in uu])
        boot[k]=ba(bymonth[draws].sum(1))
        overall[k]=dict(ba=float(ba(c.sum(0))),
                        annual={str(i):float(ba(c[yr==i].sum(0))) for i in np.unique(yr)})
        if k in pp:
            overall[k]["brier"]=float(np.mean((pp[k]-y)**2))
    paired={}
    for k in CONTROLS:
        delta=boot["mean"]-boot[k]
        wins=sum(s>overall[k]["annual"][year] for year,s in overall["mean"]["annual"].items())
        lo=float(np.quantile(delta,.05/3))
        paired[k]=dict(ci95=np.quantile(delta,[.025,.975]).tolist(),lower=lo,wins=wins,passes=lo>0 and wins>=4)
    disagreement=(calls[:,:4,None]!=calls[:,None,:4]).mean(0)
    payload=dict(n=len(y),protocol=PROTOCOL,upstream_content_sha256=hashes,numpy=np.__version__,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),scores=overall,
                 paired=paired,passes=all(u["passes"] for u in paired.values()),
                 member_order=list(pp)[:4],disagreement_matrix=disagreement.tolist())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v["ba"] for k,v in overall.items()},sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.root,args.out)
