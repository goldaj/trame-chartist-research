from pathlib import Path
import hashlib,json,sys
import numpy as np
f=Path(sys.argv[1]);pin="b3b154e6e14ee9520e5d959d2028a0a2c4b1b72636d6946fca2f16daafccf023"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
src=f.read_text();i=src.index('ref=Path("daily39/private_predictions.npz")')
V={};exec(compile(src[:i],str(f),"exec"),V)
F=V["F"];s=V["s"];ready=V["ready"];MS=V["MS"];stamp=V["stamp"]
G=np.rint(F*1e8).astype(int);Gc=np.rint(G/1000).astype(int)
def ranks(F,ix):
    d=np.stack([F[j]-F[j-21:j] for j in range(ix-2,ix+1)])
    sign=np.sign(d)
    zero=sign.sum((0,1));eq0=(d==0).sum((0,1))
    return zero,zero+eq0,zero-eq0,eq0
D=[]
for stop in range(stamp("2021"),stamp("2022"),24*MS):
    i=np.searchsorted(ready,stop,side="right")-1
    if i<23 or stop-s[i]>=16*MS or not np.all(np.diff(s[i-23:i+1])==8*MS):continue
    D.append(i)
assert len(D)==365
a,p,n,e=np.moveaxis(np.array([ranks(G,i) for i in D]),1,0)
b,_,_,E=np.moveaxis(np.array([ranks(Gc,i) for i in D]),1,0)
assert np.all(n<=a) and np.all(a<=p)
opp=lambda t:np.prod(np.sign(t),axis=1)==-1
# Bounds apply even if ties are broken differently by asset/window.
robust=((n[:,0]>0)&(p[:,1]<0))|((p[:,0]<0)&(n[:,1]>0))
assert np.all(~robust|opp(a))
res=dict(shas=[pin],days=len(D),n_comparisons=int(len(D)*3*21*2),
    exact_ties=e.sum(0).tolist(),coarse_ties=E.sum(0).tolist(),
    exact_opposite=int(sum(opp(a))),ties_to_positive_opposite=int(sum(opp(p))),
    ties_to_negative_opposite=int(sum(opp(n))),round_opposite=int(sum(opp(b))),
    robust_opposite=int(sum(robust)),different_after_round=int(sum(opp(a)!=opp(b))),
    different_after_positive=int(sum(opp(a)!=opp(p))),different_after_negative=int(sum(opp(a)!=opp(n))),
    both_positive_ties_creates=int(sum(opp(p)&~opp(a))),both_negative_ties_creates=int(sum(opp(n)&~opp(a))))
print(json.dumps(res,indent=2))
