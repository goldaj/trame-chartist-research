"""ROLLCALL: fixed agreement gate on twelve frozen D1 grammars."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import month,confusion,ba
from research.s3r_d1.compass_d1 import END
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="4bd4c05f769155bff88b074d8a3bd6e612e0330f"
CONTROLS=("additive","any","mean")
KEYS=("timbre","fundingecho","scalereversal","feartwist","backstitch","crossfade","pegscar","cipher",
      "twoworlds","crosstalk","reservoir","oilsync")


def ballot(p,q,prior):
    base=q>prior
    z=(p>prior[:,None])!=base[:,None]
    count=z.sum(1)
    avg=np.divide(np.where(z,p,0.).sum(1),count,out=q.copy(),where=count>0)
    # Round off the mean within the selected half-space.
    avg=np.where(base,np.minimum(avg,prior),np.maximum(avg,np.nextafter(prior,np.inf)))
    return {"additive":q.copy(),"rollcall":np.where(count>=3,avg,q),
            "any":np.where(count>=1,avg,q),"mean":p.mean(1)},count


def check():
    q=np.array([.7,.3,.7,.3])
    prior=np.full(4,.5)
    p=np.array([[.4,.4,.4,.8],[.8,.8,.8,.3],[.4,.4,.6,.7],[.3,.3,.3,.3]])
    d,n=ballot(p,q,prior)
    np.testing.assert_array_equal(n,[3,3,2,0])
    np.testing.assert_array_equal(d["rollcall"]>prior,[False,True,True,False])
    np.testing.assert_array_equal(d["any"]>prior,[False,True,False,False])
    assert not np.array_equal(d["mean"],d["rollcall"])


def digest(d):
    h=sha256()
    for k,v in d.items():
        h.update(k.encode())
        h.update(v.tobytes())
    return h.hexdigest()


def report(t,y,prior,pred):
    months,inv=np.unique(month(t),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    score={}; boot={}
    for name,p in pred.items():
        cm=confusion(y,p,prior)
        blocks=np.array([cm[inv==i].sum(0) for i in range(len(months))])
        boot[name]=ba(blocks[draws].sum(1))
        score[name]=dict(ba=float(ba(cm.sum(0))),brier=float(np.mean((p-y)**2)),
                         ci95=np.quantile(boot[name],[.025,.975]).tolist())
    out=dict(n=len(y),scores=score)
    if len(months)==60:
        out["paired_month"]={k:dict(ci95=np.quantile(boot["rollcall"]-boot[k],[.025,.975]).tolist(),
                                    lower_corrected=float(np.quantile(boot["rollcall"]-boot[k],.05/3)))
                             for k in CONTROLS}
    return out


def run(root,out):
    check()
    f,pin=record(root,38)
    t,y,prior,q=(f[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<END
    votes=[]; pins={}
    for n,key in enumerate(KEYS,158):
        folder=root/f"daily{n}"
        info=json.loads((folder/"metrics.json").read_text())
        with np.load(folder/"private_predictions.npz",allow_pickle=False) as z:
            p={k:z[k] for k in z.files}
        h=digest(p)
        assert h==info["predictions_content_sha256"]
        for k in ("t","y","prior","additive"):
            np.testing.assert_array_equal(f[k],p[k])
        u=p[key]
        assert np.isfinite(u).all() and (u>=0.).all() and (u<=1.).all()
        votes.append(u);pins[str(n)]=h
    pp,count=ballot(np.column_stack(votes),q,prior)
    b=report(t,y,prior,pp)
    ref=q>prior
    wrong=ref!=y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    ss={k:[] for k in pp}
    delta={}
    for key,p in pp.items():
        changed=(p>prior)!=ref
        delta[key]=dict(fixed=int((changed&wrong).sum()),broke=int((changed&~wrong).sum()),
                        mass=float(w[changed].sum()))
        cm=confusion(y,p,prior)
        for yr in np.unique(years):
            ss[key].append(float(ba(cm[years==yr].sum(0))))
    wins={k:int((np.array(ss["rollcall"])>ss[k]).sum()) for k in CONTROLS}
    oracle={}
    for limit in (1,3):
        hit=count>=limit
        v=float(w[hit&wrong].sum())
        oracle[str(limit)]=dict(cohort=int(hit.sum()),correctable=int((hit&wrong).sum()),added_ceiling=v,
                                 balanced_ceiling=v+b["scores"]["additive"]["ba"])
    proof=dict(t=t,y=y,prior=prior,count=count,**pp)
    m=dict(protocol=PROTOCOL,upstream_content_sha256=pin,sources_prediction_hashes=pins,
        pooled=b,changes=delta,annual=ss,years_positive=wins,diagnostic_not_predictions=oracle,
        passes=all(b["paired_month"][k]["lower_corrected"]>0 and wins[k]>=4 for k in CONTROLS),
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        predictions_content_sha256=digest(proof),numpy=np.__version__)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(m,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.root,cli.out)
