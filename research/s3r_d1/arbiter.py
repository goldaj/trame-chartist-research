"""ARBITER-D1: select a dissenting distribution on daily history."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_exotic.orbit import ridge
from research.s3r_d1.compass_d1 import daily,cohort,encode as original,DAY,END
from research.s3r_d1.quarter import check as check_base

from research.s3r_d1 import twin as base_twin

from research.s3r_d1.anchormark_d1 import record

from research.s3r_d1.union import ARCHIVES, mass

PROTOCOL="22887122d95ea52b040bba21fa6206cfb4720eb5"
CONTROLS=("additive","margin","rotated")


def predict(base,x,prior,y,train,score):
    opp=(x>prior[:,None])!=(base>prior)[:,None]
    n=opp.sum(1)
    target=score&(n>0)
    train_use=train&(n>0)
    probs={k:base[score].copy() for k in ("additive","arbiter","margin","rotated")}
    if not np.any(train_use) or not np.any(target):
        return probs,{"n":int(train_use.sum()),"cells":{}}
    prevalence=y[train].mean()
    assert 0<prevalence<1
    w=np.where(y[train_use],.5/prevalence,.5/(1-prevalence))
    err=((base[train_use]>prior[train_use])!=y[train_use])
    dist=np.abs(base-prior)
    b=np.searchsorted(np.quantile(dist[train_use],[.25,.5,.75]),dist,"right")
    z=3*b+np.maximum(n,1)-1
    alt=np.divide((x*opp).sum(1), n,out=base.copy(),where=n>0)
    diagnostics={}
    for name in ("arbiter","margin","rotated"):
        field=b if name=="margin" else z
        size=4 if name=="margin" else 12
        u=field[train_use]
        ww,ee=(np.roll(w,17),np.roll(err,17)) if name=="rotated" else (w,err)
        count=np.bincount(u,minlength=size)
        totals=np.bincount(u,weights=ww,minlength=size)
        errors=np.bincount(u,weights=ww*ee,minlength=size)
        phat=(12+errors)/(24+totals)
        gate=target&(count[field]>=15)&(phat[field]>.52)
        probs[name][gate[score]]=alt[gate]
        diagnostics[name]={"n_by_cell":count.tolist(),"phat":phat.tolist(),"switch":int(gate.sum())}
    return probs,{"n":int(train_use.sum()),"cells":diagnostics}


def check():
    n=402
    t=np.arange(n)
    base=np.full(n,.55)
    other=np.tile([.40,.53,.45],(n,1))
    prior=np.full(n,.5)
    y=t%5==0
    other[200:400]=.6
    y[200:400]=~y[200:400]
    p,d=predict(base,other,prior,y,t<400,t>=400)
    assert d["cells"]["arbiter"]["switch"]==2
    np.testing.assert_allclose(p["arbiter"],.425,atol=1e-14)
    y[400:]=~y[400:]
    for k,q in predict(base,other,prior,y,t<400,t>=400)[0].items():
        np.testing.assert_array_equal(p[k],q)
    p,d=predict(base,other,prior,y,t<14,t>=400)
    np.testing.assert_array_equal(p["arbiter"],base[-2:])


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
    out["paired_month"]={k:dict(delta=score["arbiter"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["arbiter"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["arbiter"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    z,h=record(root,38)
    t,y,prior,base=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<END
    panel=[]; hashes={38:h}
    for num,(name,ref) in ARCHIVES.items():
        if num==38:
            continue
        a,ch=record(root,num)
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(a[k],z[k])
        np.testing.assert_array_equal(a[ref],base)
        panel.append(a[name])
        hashes[num]=ch
    x=np.column_stack(panel)
    q={k:np.empty_like(base) for k in ("additive","arbiter","margin","rotated")}
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    folds={}
    calibration={}
    for year in np.unique(years):
        m=years==year
        a=int(year.astype("datetime64[s]").astype(int))
        pp,details=predict(base,x,prior,y,t<a-20*DAY,m)
        for k in q:
            q[k][m]=pp[k]
        folds[str(year)]={k:float(ba(confusion(y[m],v[m],prior[m]).sum(0))) for k,v in q.items()}
        calibration[str(year)]=details
    joined=report(t,y,prior,q)
    joined["years_positive"]={k:sum(f["arbiter"]>f[k] for f in folds.values()) for k in CONTROLS}
    joined["passes"]=min(joined["years_positive"].values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values())
    shifted=(q["arbiter"]>prior)!=(base>prior)
    joined["n_changed"]=int(shifted.sum())
    joined["absolute_delta_bound"]=float(.5*(shifted[y].mean()+shifted[~y].mean()))
    proof={"t":t,"y":y,"prior":prior,**q}
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    c=(q["arbiter"]>prior)!=(base>prior)
    wrong=(base>prior)!=y
    joined["fixed_n"]=int((c&wrong).sum())
    joined["broken_n"]=int((c&~wrong).sum())
    agg={"protocol":PROTOCOL,"source_sha256":SOURCE,"upstream_hashes":hashes,
         "annual":folds,"calibration":calibration,"pooled":joined,
         "implementation_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
         "predictions_content_sha256":dig.hexdigest(),"numpy":np.__version__}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(agg,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",**proof)
    print(json.dumps(agg,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    cli=p.parse_args()
    run(cli.data,cli.out,cli.root)
