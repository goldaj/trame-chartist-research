from pathlib import Path
from fractions import Fraction
import hashlib,json,sys,contextlib,io,runpy
import numpy as np
from scipy.stats import hypergeom
p,h,fx,j,vol,z=map(Path,sys.argv[1:7])
assert hashlib.sha256(z.read_bytes()).hexdigest()=="c90b01d0c2d360589a2a14cbab67cb0a6f916b2a7b59a9961198ae4f5ebde266"
assert hashlib.sha256(j.read_bytes()).hexdigest()=="711fa6b815f143500e14f06531c02adc8755ceeab668388c1eb9b74f8ce00eed"
pin="b13ff792051ada1ccbf30a1214f38c6c010b3f9c68684ba5c1802249a093f570"
hpin="42585d34119eaa2320a93b7ed1db54e41ad2083ee527f8af202f4208877be5e6"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin and hashlib.sha256(h.read_bytes()).hexdigest()==hpin
src=p.read_text();i=src.index("outcome={}")
orig=sys.argv[:];g={}
try:
    sys.argv=[orig[0],*orig[7:]];exec(compile(src[:i],str(p),"exec"),g)
    sys.argv=[str(h),str(fx)]
    with contextlib.redirect_stdout(io.StringIO()):
        H=runpy.run_path(str(h))
    sys.argv=[str(j),str(fx),str(vol)]
    with contextlib.redirect_stdout(io.StringIO()):
        J=runpy.run_path(str(j))
    sys.argv=[str(z)]
    with contextlib.redirect_stdout(io.StringIO()):
        Z=runpy.run_path(str(z))
finally:sys.argv=orig
for v in (H,J):
    for t,r in zip((v["t"],v["y"],v["p"],v["P"]["CUT"]),g["ref"]):np.testing.assert_equal(t,r)
m=g["m"];B=g["B"];y=g["y"];o=g["o"];base=g["base"];w=g["w"];A=g["A"]
U=A.any(1)|((H["P"]["phase"][m]>g["p"])!=B);bad=(B!=y);remaining=bad&~U
for v,r in zip((Z['t'],Z['y'],Z['p'],Z['q']),g['ref']):np.testing.assert_equal(v,r)
U|=(J["P"]["spot"][m]>g["p"])!=B
remaining=bad&~U
assert sum(U&bad)==225
from research.token_grammar.triscope import fit
x=Z["X"];zz=Z["o"];lo=1609459200;hi=1640995200
assert np.array_equal(m,(zz>=lo)&(Z["t"]<hi))
tr=Z["ok"]&(Z["t"]<lo-86400);ev=Z["ok"]&m
P={}
for name,F in [("common",x[:,:4]),("ordered",x[:,:7]),("swapped",np.c_[x[:,:4],x[:,7:]])]:
    z=Z["q"].copy();z[ev]=fit(F,Z["q"],Z["y"],tr,ev);P[name]=z
    precision=(z[m]>g["p"])==y
    assert np.isclose((precision[y].mean()+precision[~y].mean())/2,Z["res"]["2021"]["scores"][name]["ba"])
counts=[int(sum(~y)),int(sum(y))]
def dist(N,E,K):
    lo=max(0,E+K-N);hi=min(E,K)
    a=np.zeros(hi+1);a[lo:]=hypergeom.pmf(np.arange(lo,hi+1),N,E,K)
    return a
assert np.isclose(dist(8,3,2).sum(),1)
def cap(c):
    covered=bad&c
    return Fraction(int(sum((~bad|covered)&~y)),2*counts[0])+Fraction(int(sum((~bad|covered)&y)),2*counts[1])
old=cap(U);out={}
for name in ("ordered","common","swapped"):
    v=(P[name][m]>g["p"])!=B
    new=remaining&v
    k=[int(sum(new&~y)),int(sum(new&y))]
    Q=[np.array([1.]),np.array([1.])]
    for week in np.unique(o//604800):
        for side in (False,True):
            b=(o//604800==week)&(B==side);n=int(sum(b))
            if n:
                c=int(not side);Q[c]=np.convolve(Q[c],dist(n,int(sum(b&remaining)),int(sum(b&v))))
    w0=np.arange(len(Q[0]))[:,None]*counts[1]+np.arange(len(Q[1]))[None,:]*counts[0]
    threshold=k[0]*counts[1]+k[1]*counts[0]
    p_tail=float(np.clip(np.sum((Q[0][:,None]*Q[1][None,:])[w0>=threshold]),0,1))
    oracle=cap(U|v);need=(Fraction(3,5)-oracle)*2*min(counts)
    out[name]=dict(out_of_union=int(sum(new)),shared_repairs=int(sum(bad&U&v)),harm=int(sum(~bad&v)),oracle=float(oracle),
      added_pp=float(100*(oracle-old)),min_additional_repairs_to_60=-(-need.numerator//need.denominator),conditional_null=p_tail)
print(json.dumps(dict(n=len(y),old_oracle=float(old),base=base,new_expert=out),indent=2))
