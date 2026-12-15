from pathlib import Path
import contextlib,hashlib,io,json,sys,runpy
import numpy as np
pins=["4d145f7326d7d379c332bf59b420756f8acf74f5518dfbbadd57401a1d9c9298",
      "d28f8ffc45064283f5a58f9d7e67662013624fbd3963cbb996a730606c8b65f6",
      "b2dda10c974c4c82719d33b924f2c4e14866d1645efcdf0acd888b7d76786323",
      "0efe2cb7f39cc3572b76c392ba3c3a21037b2498522180357cf3d3c702d1ec74"]
keys=[("debt","M","ordered","canonical_sort"),("stack","M","ordered","canonical_sort"),
 ("minute","P","first","extrema"),("equities","P","relative","lagged_relative")]
args=sys.argv[:];out={};ref=None
for i,(k,b,x,z) in enumerate(keys):
    f=Path(args[i+1]);assert hashlib.sha256(f.read_bytes()).hexdigest()==pins[i]
    try:
        sys.argv=[str(f),*(args[5:] if k=="equities" else [])]
        with contextlib.redirect_stdout(io.StringIO()):
            q=runpy.run_path(str(f))
    finally:sys.argv=args
    R=[q[v] for v in ("t","y","p")]
    R.append(q[b]["CUT"])
    if ref is None:ref=R
    else:
        for a,w in zip(ref,R):np.testing.assert_equal(a,w)
    out[k]=[q[b][x],q[b][z]]
t,y,p,q=ref;o=t-3600
m=(o>=int(np.datetime64("2021","s").astype(int)))&(t<1640995200)
assert sum(m)==8759 and max(t)<1640995200
p,y,o,q=[u[m] for u in (p,y,o,q)]
B=q>p;good=B==y
w=np.where(y,.5/sum(y),.5/sum(~y));base=float(w[good].sum())
A=np.stack([(a[0][m]>p)!=B for a in out.values()],axis=1)
C=np.stack([(a[1][m]>p)!=B for a in out.values()],axis=1)
# The menu uses nonduplicate output sequences and no exact complements.
assert len({u.tobytes() for u in A.T})==len(keys)
assert not any(np.all(x==~z) for x in A.T for z in A.T)
def stats(a):
    coverage=(a&(~good)[:,None])
    all_covered=coverage.any(1)
    n=coverage.sum(1)
    B=sum(n>=2)
    s=np.sort(w[all_covered])[::-1]
    return dict(covered=int(all_covered.sum()),overlap=int(B),exclusive=coverage[n==1].sum(0).tolist(),
        budgets={str(budget):float(base+s[:budget].sum()) for budget in (180,350,525,len(y))})
outcome={}
for name,A0 in [("actual",A),("matched_design",C)]:
    result=stats(A0)
    result["individual"]={k[0]:dict(changed=int(r.sum()),repair=int(sum(r&~good)),harm=int(sum(r&good)),
      ba=float(w[good^r].sum())) for r,k in zip(A0.T,keys)}
    result["consensus_adjustment"]=float(w[good^(A0.sum(1)>2)].sum())
    outcome[name]=result
g=[np.flatnonzero((B==b)&(o//604800==j)) for j in np.unique(o//604800) for b in (False,True)]
rg=np.random.default_rng(20261215);null=[]
for _ in range(512):
    a=A.copy()
    for ix in g:a[ix]=A[rg.permutation(ix)]
    null.append(float(w[(~good)&a.any(1)].sum()))
real=outcome["actual"]["budgets"][str(len(y))]-base
print(json.dumps(dict(n=len(y),base=base,models=outcome,null_pp=(100*np.quantile(null,[.05,.5,.95])).tolist(),
     null_ge=int(sum(x>=real-1e-12 for x in null))),indent=2))
