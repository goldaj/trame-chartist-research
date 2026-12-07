"""UNION: a consensus gate and an exact chosen-direction upper bound."""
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

from research.s3r_exotic.reckon import record

PROTOCOL="2cbbc8dab55711d00bfc4f062626ec409e5b6d72"
CONTROLS=("additive","major","mean")
ARCHIVES={54:("cut","cut"),171:("crosscut","ridge"),182:("tessella","ridge"),183:("masklex","additive")}


def arms(base,other,prior):
    flags=(other>prior[:,None])!=(base>prior)[:,None]
    n=flags.sum(1)
    majority=np.divide((flags*other).sum(1),n,out=base.copy(),where=n>=2)
    return {"additive":base,"union":np.where(n==3,other.mean(1),base),
            "major":majority,"mean":np.c_[base,other].mean(1)},n


def mass(y,f):
    return float(.5*(f[y].mean()+f[~y].mean()))


def check():
    prior=np.full(4,.5)
    b=np.array([.6,.4,.5,.5])
    x=np.array([[.4,.4,.4],[.6,.6,.4],[.5,.4,.4],[.6,.5,.4]])
    q,n=arms(b,x,prior)
    np.testing.assert_array_equal(n,[3,2,0,1])
    np.testing.assert_allclose(q["union"],[.4,.4,.5,.5])
    np.testing.assert_allclose(q["major"],[.4,.6,.5,.5])
    y=np.array([False,True,False,True])
    fix=((b>prior)!=y)&(n>0)
    assert mass(y,fix)==.75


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
    out["paired_month"]={k:dict(delta=score["union"]["ba"]-score[k]["ba"],
          ci95=np.quantile(boot["union"]-boot[k],[.025,.975]).tolist(),
          lower_corrected=float(np.quantile(boot["union"]-boot[k],.05/3)))
          for k in CONTROLS}
    return out


def run(folder,out,root):
    check()
    z,h=record(root,54)
    t,y,prior,base=[z[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and t.max()<END
    panel=[]; hashes={54:h}
    for num,(name,ref) in ARCHIVES.items():
        if num==54:
            continue
        a,ch=record(root,num)
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(a[k],z[k])
        np.testing.assert_array_equal(a[ref],base)
        panel.append(a[name])
        hashes[num]=ch
    q,n=arms(base,np.column_stack(panel),prior)
    joined=report(t,y,prior,q)
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    folds={}
    for year in np.unique(years):
        m=years==year
        folds[str(year)]={k:float(ba(confusion(y[m],v[m],prior[m]).sum(0))) for k,v in q.items()}

    joined["years_positive"]={k:sum(f["union"]>f[k] for f in folds.values()) for k in CONTROLS}
    joined["passes"]=min(joined["years_positive"].values())>=4 and all(v["lower_corrected"]>0 for v in joined["paired_month"].values())
    shifted=(q["union"]>prior)!=(base>prior)
    joined["n_changed"]=int(shifted.sum())
    joined["absolute_delta_bound"]=float(.5*(shifted[y].mean()+shifted[~y].mean()))
    proof={"t":t,"y":y,"prior":prior,**q}
    dig=sha256()
    for k,v in proof.items():
        dig.update(k.encode());dig.update(v.tobytes())
    fix=((base>prior)!=y)&(n>0)
    oracle=np.where(fix,y,base>prior)
    diag={"disputed_n":int((n>0).sum()),"dispute_mass":mass(y,n>0),
          "fixable_n":int(fix.sum()),"fixable_mass":mass(y,fix),
          "oracle_ba":mass(y,oracle==y),
          "vote_counts":np.bincount(n,minlength=4).tolist()}
    assert np.isclose(diag["oracle_ba"],joined["scores"]["additive"]["ba"]+diag["fixable_mass"])
    agg={"protocol":PROTOCOL,"source_sha256":SOURCE,"upstream_hashes":hashes,
         "annual":folds,"pooled":joined,"diagnostic":diag,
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
