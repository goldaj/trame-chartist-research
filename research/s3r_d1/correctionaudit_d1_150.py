"""Audit correction and breakage for frozen D1 runs 101–149."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import ba,month
from research.s3r_exotic.reckon import group,block_scores
from research.s3r_d1.anchormark_d1 import record

PROTOCOL="c1fcef2928484db85727618644ff68023bd6af83"

def band(samples,points,alpha=.975):
    return float(np.quantile(np.max(np.abs(samples-points),axis=1),alpha))

def decompose(d,y):
    correct=d==y[:,None]
    def weighted(x):
        return .5*(x[y].mean(0)+x[~y].mean(0))
    return weighted(correct&~correct[:,:1]),weighted(~correct&correct[:,:1])


def check_decompose():
    y=np.array([True,True,True,False])
    b=np.array([True,True,False,True])
    d=np.c_[b,y,b&~y]
    fix,broken=decompose(d,y)
    np.testing.assert_allclose(fix,[0.,2/3,0.])
    np.testing.assert_allclose(broken,[0.,0.,1/3])


def check():
    p={"twin":np.array([.6,.4,.5,.5]),"same":np.array([.9,.1,.3,.2]),"equal":np.array([.6,.4,.5,.5])}
    a,b=group(p,.5,"twin")
    assert a==[["twin","equal"],["same"]] and b==[["twin","same","equal"]]
    q=np.array([[0.,.5],[0.,.5]])
    assert band(q,np.array([0.,.5]))==0.

def run(root,out):
    check()
    check_decompose()
    seed,sha=record(root,38)
    t,y,prior=(seed[k] for k in ("t","y","prior"))
    assert len(t)==1826 and t.max()<int(np.datetime64("2022","s").astype(int))
    prefs={"twin":seed["additive"]}
    provenance={"38":sha}
    rejected={}
    for i in range(101,150):
        if not (root/f"daily{i}/private_predictions.npz").exists():
            rejected[str(i)]="no private predictions"
            continue
        try:
            r,s=record(root,i)
        except (ValueError,OSError,AssertionError,KeyError) as e:
            rejected[str(i)]=type(e).__name__
            continue
        bad=[k for k in ("t","y","prior") if k not in r or not np.array_equal(seed[k],r[k])]
        if bad:
            rejected[str(i)]="noncanonical "+",".join(bad)
            continue
        provenance[str(i)]=s
        for k,v in r.items():
            if k not in ("t","y","prior") and v.shape==y.shape and v.dtype.kind=="f" and np.isfinite(v).all() and (v>=0).all() and (v<=1).all():
                prefs[f"{i}:{k}"]=v
    gp,gd=group(prefs,prior,"twin")
    pnames=[g[0] for g in gp]
    dnames=[g[0] for g in gd]
    d=np.column_stack([prefs[k]>prior for k in dnames])
    p=np.column_stack([prefs[k] for k in pnames])
    sq=(p-y[:,None])**2
    periods=month(t)
    _,inv,counts=np.unique(periods,return_inverse=True,return_counts=True)
    n=len(counts)
    draws=np.random.default_rng(20261206).integers(n,size=(2000,n))
    weights=np.zeros((len(draws),n))
    np.add.at(weights,(np.arange(len(draws))[:,None],draws),1)
    ds=block_scores(d,y,inv)
    boots_d=ba((weights@ds.reshape(n,-1)).reshape(-1,len(dnames),4))
    ps=np.stack([sq[inv==i].sum(0) for i in range(n)])
    boots_p=(weights@ps)/(weights@counts)[:,None]
    dv=ba(ds.sum(0)); pv=sq.mean(0)
    dd=dv-dv[0]; dp=pv[0]-pv
    changed=d!=d[:,:1]
    fix,breakage=decompose(d,y)
    mass=fix+breakage
    np.testing.assert_allclose(fix-breakage,dd,rtol=0.,atol=2e-15)
    fraction=np.divide(fix,mass,out=np.zeros_like(fix),where=mass>0)
    strata=[]
    for lo,hi in ((0.,.01),(.01,.05),(.05,.15),(.15,1.01)):
        ok=(mass>=lo)&(mass<hi)&(mass>0)
        strata.append(dict(bounds=[lo,hi],n=int(ok.sum()),n_improved=int((ok&(dd>1e-14)).sum()),
                           median_correction_fraction=float(np.median(fraction[ok])) if ok.any() else None))
    need=.70-dv[0]
    by_mass=dict(needed=float(need),profiles_enough=int((mass>=need).sum()),
                 profiles_too_few=int((mass<need).sum()),profiles_1pct_or_less=int((mass<=.01).sum()),
                 median=float(np.median(mass)),max=float(mass.max()),enough_fixes_even_without_breakage=int((fix>=need).sum()), n_hit_70=int((dv>=.70).sum()),strata=strata,
                 enough_fixes_identifiers=[dnames[i] for i in np.flatnonzero(fix>=need)])
    da=boots_d-boots_d[:,:1]; pa=boots_p[:,:1]-boots_p
    rd,rp=[float(np.quantile(np.max(q-v,axis=1),.95)) for q,v in ((da,dd),(pa,dp))]
    raw_radius=band(boots_d,dv,.95)
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)
    by_year=np.unique(years)
    annual_d=ba(block_scores(d,y,years))
    annual_p=np.array([sq[years==i].mean(0) for i in by_year])
    wins_d=(annual_d>annual_d[:,:1]).sum(0)
    wins_p=(annual_p<annual_p[:,:1]).sum(0)
    def rows(names,groups,value,delta,radius,wins):
        idx=np.argsort(-delta,kind="stable")[:8]
        return [dict(representative=names[i],aliases=groups[i],score=float(value[i]),
                     gain=float(delta[i]),lower=float(delta[i]-radius),years_won=int(wins[i]),**(dict(fixed_mass=float(fix[i]),broken_mass=float(breakage[i]),correction_fraction=float(fraction[i])) if names is dnames else {})) for i in idx]
    metrics=dict(protocol=PROTOCOL,window=[101,149],numpy=np.__version__,n=len(y),n_archives=len(provenance)-1,
        n_vectors=len(prefs),n_probabilities=len(gp),n_decisions=len(gd),rejected=rejected,provenance=provenance,
        decision_mass=by_mass,direction=dict(point_max=float(dv.max()),max_descriptive_upper=float(dv.max()+raw_radius),
          delta_radius=rd,n_lower_positive=int((dd>rd).sum()),n_qualified=int(((dd>rd)&(wins_d>=4)).sum()),
          near_reference_leaders=rows(dnames,gd,dv,dd,rd,wins_d)),
        brier=dict(point_min=float(pv.min()),delta_radius=rp,n_lower_positive=int((dp>rp).sum()),
            n_qualified=int(((dp>rp)&(wins_p>=4)).sum()),near_reference_leaders=rows(pnames,gp,pv,dp,rp,wins_p)),
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in metrics.items() if k not in ("provenance",)}))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.out)
