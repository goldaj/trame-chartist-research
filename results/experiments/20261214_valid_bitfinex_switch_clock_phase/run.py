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
def clock(events,h,phi,S,H):
 groups=defaultdict(Counter)
 dropped=0
 for t,x in events:
  start=(t-phi)//h*h+phi
  end=start+h-1
  if start>=S and end<=H: groups[end][x]+=1
  else:dropped+=1
 first={3:None,10:None};d={0:(0,0)}
 for e,c in sorted(groups.items()):
  nxt={}
  for (f,l),(lo,hi) in table(c[1],c[-1]).items():
   for prev,(a,b) in d.items():
    z=int(prev!=0 and prev!=f);aa=a+lo+z;bb=b+hi+z
    if l in nxt:aa=min(aa,nxt[l][0]);bb=max(bb,nxt[l][1])
    nxt[l]=(aa,bb)
  d=nxt
  L=min(a for a,b in d.values())
  for k in first:
   if first[k] is None and L>=k:first[k]=e
  if first[10] is not None:break
 return first,dropped
import datetime as dt,hashlib,sys
from pathlib import Path
p=Path(sys.argv[1]); b=(p/'manifest.json').read_bytes()
assert hashlib.sha256(b).hexdigest()=="5663db421b72af3a94457ade6cb150209fd4db8eb5ab040af8f17d78a2608ba1"
m=json.loads(b);assert len(m)==387
out=defaultdict(Counter); ret=defaultdict(list); absolute=defaultdict(list)
for key,x in m.items():
 f=p/(key+'.json')
 if not f.exists():continue
 z=f.read_bytes();assert x['valid'] and hashlib.sha256(z).hexdigest()==x['sha256']
 o=dt.datetime.strptime(key,'%Y%m%dT%H').replace(tzinfo=dt.timezone.utc)
 assert o.year in (2019,2020,2021)
 S=int(o.timestamp()*1000)-17*60000; H=S+720000-1
 ev=[(t,1 if v>0 else -1) for _,t,v,_ in json.loads(z)]
 assert all(S<=t<=H for t,_ in ev)
 clocks=[clock(ev,100,j,S,H) for j in range(0,100,20)]
 orig,_=clock(ev,1,0,S,H)
 for k in (3,10):
    c=out[k]; c['windows']+=1
    R=[t[k] for t,_ in clocks]
    common=max(R) if None not in R else None
    c['original']+=orig[k] is not None;c['fixed']+=R[0] is not None;c['common']+=common is not None
    c['lost_by_phase']+=R[0] is not None and common is None
    c['boundary_drops_some_phase']+=any(d>0 for _,d in clocks)
    if common is not None:
     assert orig[k] is not None and orig[k]<=common and R[0]<=common
     gap=common-R[0];ret[k].append(gap);absolute[k].append(common-orig[k])
     c['at_least_100ms']+=gap>=100
assert out[3]['windows']==285
print(json.dumps({k:dict(c,median_phase_delay=float(np.median(ret[k])),max_phase_delay=max(ret[k]),median_vs_original=float(np.median(absolute[k])),max_vs_original=max(absolute[k])) for k,c in out.items()},indent=2))
