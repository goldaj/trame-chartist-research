from pathlib import Path
import hashlib,io,contextlib,json,sys
import numpy as np
p=Path(sys.argv[1]);raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="15fdab612aa3b4f71368476a5d54e2a1b7c5cde15a9746fa1cb0bf575dd979fb"
s=raw.decode()
anchor='    hits=(pred>p[:,None])==y[:,None];'
assert s.count(anchor)==1
s=s.replace(anchor,'    globals()["grid"]=(t,y,p,pred)\n'+anchor)
fields={"__name__":"__main__"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(s,str(p),"exec"),fields)
t,y,p,P=fields["grid"];D=P>p[:,None];B=D[:,0]
assert len(y)==1826 and t.max()<1640995200 and np.all(np.diff(t)>0)
bad=B!=y
w=np.where(y,.5/sum(y),.5/sum(~y))
BA=float(w[~bad].sum())
T=np.any(D[:,[1,4]]!=B[:,None],axis=1)
C=np.any(D[:,[2,3]]!=B[:,None],axis=1)
def cap(c,budget):
    w0=np.sort(w[bad&c])[::-1]
    return BA+float(sum(w0[:budget]))
M=t.astype("datetime64[s]").astype("datetime64[M]")
G=[np.flatnonzero((M==m)&(B==b)) for m in np.unique(M) for b in (False,True)]
rng=np.random.default_rng(20261215)
def added(c):
    return float(w[bad&c&~T].sum())
a=added(C)
null=[]
for _ in range(512):
    c=C.copy()
    for g in G:c[g]=C[rng.permutation(g)]
    null.append(added(c))
result=dict(n=len(y),dig=hashlib.sha256(raw).hexdigest(),base=BA,
  corrections=dict(control=int(sum(bad&T)),debt=int(sum(bad&C)),exclusive=int(sum(bad&C&~T)),common=int(sum(bad&T&C))),increment_pp=100*a,
  concordant_null_ge=int(sum(n+1e-12>=a for n in null)),null_median_pp=float(100*np.median(null)),
  budgets={str(budget):[cap(T,budget),cap(T|C,budget)] for budget in (18,36,90,1826)})
print(json.dumps(result,indent=2))
