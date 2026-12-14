import sys,json,hashlib
from pathlib import Path
import numpy as np
f,k,p=sys.argv[1:]
src=Path(f).read_bytes();assert hashlib.sha256(src).hexdigest()=="4a8de839288a90921f01a1aed6dd2e08dbad133a3a967c76cab43346d8c6d8f1"
a=src.decode();needle=" out[name]={'train':int(sum(tr))}"
assert a.count(needle)==1
a=a.replace(needle," stash[name]=(q['position'].copy(),u['position'].copy())\n"+needle)
sys.argv=[f,k,p];G={'stash':{},'print':lambda *_:None}
exec(compile(a,f,'exec'),G)
o,t,y,B=map(G.get,['o','t','y','B'])
candidate,U=G['stash']['long']; diff=candidate!=B
train=(o>=1577836800)&(t<1609459200); test=(o>=1609459200)&(t<1640995200)
M=abs(G['p']-G['s'])
Q=np.searchsorted(np.quantile(M[train&diff],[.2,.4,.6,.8]),M,side='right')
cuts=np.quantile(M[train&diff],[.2,.4,.6,.8])
z=1.6448536269514722
def lower(r,n):
 if not n:return 0.
 p=r/n;return (p+z*z/(2*n)-z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
def routed(slices):
 meta=[]; out=B.copy();pred=G['p'].copy()
 for group in slices:
  for side in (False,True):
   q=group&(B==side)&diff
   n=int(sum(train&q));r=int(sum(train&q&(candidate==y)));w=lower(r,n)
   use=n>=80 and w>.5
   meta.append(dict(n=n,repairs=r,lower=w,enabled=bool(use),test_opportunities=int(sum(test&q))))
   if use:out[test&q]=candidate[test&q];pred[test&q]=U[test&q]
 return dict(cells=meta,score=G['score'](test,out,pred))
print(json.dumps(dict(base=G['score'](test,B,G['p']),fixed=G['score'](test,candidate,U),train_cuts=cuts.tolist(),quintiles=routed([Q==j for j in range(5)]),aggregate=routed([np.ones(len(B),bool)]))))
