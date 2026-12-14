from functools import lru_cache
from itertools import product, permutations
import json
@lru_cache(None)
def brute(a,b):
    return set(permutations((1,)*a+(-1,)*b))
def score(w):
    return sum(a!=b for a,b in zip(w,w[1:]))
def table(a,b):
    out={}
    for r in range(1,a+b+1):
        for first in (-1,1):
            last=first*(-1 if r%2==0 else 1)
            p=(r+(r%2)*first)//2; n=r-p
            if (p<=a if p else a==0) and (n<=b if n else b==0):
                k=first,last
                out[k]=(*((min(out[k][0],r-1),max(out[k][1],r-1)) if k in out else (r-1,r-1)),)
    return out
def bounds(gs):
    d={0:(0,0)}
    for g in gs:
        nxt={}
        for (f,l),(lo,hi) in table(*g).items():
            for prev,(a,b) in d.items():
                z=int(bool(prev) and prev!=f)
                aa,bb=a+lo+z,b+hi+z
                if l in nxt:aa,bb=min(aa,nxt[l][0]),max(bb,nxt[l][1])
                nxt[l]=aa,bb
        d=nxt
    return min(a for a,b in d.values()),max(b for a,b in d.values())

from collections import Counter,defaultdict
import numpy as np
def clock(events,h,phi,H):
 groups=defaultdict(Counter)
 for t,x in events:
  end=(t-phi)//h*h+phi+h-1
  if end<=H: groups[end][x]+=1
 first=None;d={0:(0,0)}
 for e,c in sorted(groups.items()):
  nxt={}
  for (f,l),(lo,hi) in table(c[1],c[-1]).items():
   for prev,(a,b) in d.items():
    z=int(prev!=0 and prev!=f);aa=a+lo+z;bb=b+hi+z
    if l in nxt:aa=min(aa,nxt[l][0]);bb=max(bb,nxt[l][1])
    nxt[l]=(aa,bb)
  d=nxt
  if first is None and min(a for a,b in d.values())>=10:first=e
 return first,min(a for a,b in d.values()),max(b for a,b in d.values())
def run():
 rng=np.random.default_rng(20261214)
 out=Counter();delay=[]
 for i in range(4000):
  ti=rng.integers(50,size=16);sg=2*rng.integers(2,size=16)-1
  ev=list(zip(ti,sg))
  times=[clock(ev,5,p,49)[0] for p in range(5)]
  allphase=max(times) if None not in times else None
  out['all']+=int(allphase is not None)
  out['fixed']+=int(times[0] is not None)
  out['lost']+=int(times[0] is not None and allphase is None)
  if allphase is not None:
   a=allphase-times[0];assert a>=0;delay.append(int(a))
  r=[clock(ev,h,0,39)[1:] for h in (1,5,10,20)]
  assert all((u<=x and y<=v) for (x,y),(u,v) in zip(r,r[1:]))
  for phi in range(5):
   past=clock(ev,5,phi,24)
   rev=[(t,x if t<=24 else -x) for t,x in ev]
   assert past==clock(rev,5,phi,24)
 fixture=[clock([(2+5*j,1 if j%2 else -1) for j in range(11)],5,p,60)[0] for p in range(5)]
 assert fixture==[54,55,56,52,53]
 return dict(fixture=fixture,flows=4000,counts=out,delayed=sum(v>0 for v in delay),max_delay=max(delay,default=0),median_delay=float(np.median(delay)) if delay else None)
if __name__=="__main__":
 print(json.dumps(run(),indent=2))
