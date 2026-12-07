"""FORKTEST: artificial classifier reliability needed on frozen disagreements."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_d1.union import ARCHIVES, record, arms
from research.s3r_d1.compass_d1 import END

PROTOCOL="a88e9af4acb2aa810db27af74cca86a9f0419023"
RATES=(0.,.5,.6,.7,.8,.85,.9,.95,1.)

def expectation(base,repair,ruin,s,c):
    return base+s*repair-(1-c)*ruin

def check():
    assert np.isclose(expectation(.55,.22,.28,1.,1.),.77)
    assert np.isclose(expectation(.55,.22,.28,0.,1.),.55)
    assert np.isclose(expectation(.55,.25,.25,.5,.5),.55)
    assert expectation(.55,.22,.28,.7,.8)<expectation(.55,.22,.28,.7,.9)

def run(root,out):
    check()
    z,h=record(root,38)
    t,y,p0,q=(z[k] for k in ("t","y","prior","additive"))
    assert y.dtype==np.bool_ and len(y)==1826 and t.max()<END
    panel=[]; hashes={38:h}
    for num,(name,ref) in ARCHIVES.items():
        if num==38:
            continue
        a,ch=record(root,num)
        for k in ("t","y","prior"):
            np.testing.assert_array_equal(a[k],z[k])
        np.testing.assert_array_equal(a[ref],q)
        panel.append(a[name])
        hashes[num]=ch
    _,n=arms(q,np.column_stack(panel),p0)
    d=q>p0
    use=n>0
    orig=d==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    wrong=use&~orig; right=use&orig
    base=float(w[orig].sum())
    repair=float(w[wrong].sum())
    ruin=float(w[right].sum())
    old=json.loads((root/"daily114"/"metrics.json").read_text())["diagnostic"]
    assert old["fixable_n"]==wrong.sum() and old["disputed_n"]==use.sum()
    assert np.isclose(old["oracle_ba"],base+repair)
    rng=np.random.default_rng(20261206)
    u=rng.random((2000,int(use.sum())))
    sep={k:(u[:,wrong[use]]<=k)@w[wrong] for k in RATES}
    harmed={k:(u[:,right[use]]<1.-k)@w[right] for k in RATES}
    grid={}
    for s in RATES:
        for c in RATES:
            v=base+sep[s]-harmed[c]
            ex=expectation(base,repair,ruin,s,c)
            assert abs(v.mean()-ex)<.003
            grid[f"{s:.2f}/{c:.2f}"]=dict(expected=ex,quantiles=np.quantile(v,[.05,.5,.95]).tolist(),
                                         proportion_at_target=float((v>=.7).mean()))
    bound={str(c):(.7-base+(1-c)*ruin)/repair for c in RATES}
    result=dict(protocol=PROTOCOL,upstream_hashes=hashes,n=int(len(y)),null_is_fixed_cohort=True,
        classes=dict(error=int(wrong.sum()),correct=int(right.sum())),base=base,
        fixable_mass=repair,false_correction_mass=ruin,oracle=base+repair,
        required_sensitivity=bound,grid=grid,numpy=np.__version__,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="grid"},sort_keys=True))
    print({k:grid[k] for k in ("0.70/0.70","0.80/0.80","0.85/0.85","0.90/0.90","0.95/0.95")})

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.out)
