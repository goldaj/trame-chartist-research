from functools import lru_cache
from itertools import product, permutations
import json
@lru_cache(None)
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

from pathlib import Path
from collections import Counter,defaultdict
import hashlib,sys
def analyze(groups):
 d={0:(0,0)}
 was=was_p=0; ns=np=0
 F={k:[None]*4 for k in (3,10)}
 for t,(a,b) in sorted(groups.items()):
  switch=table(a,b)
  nxt={}
  for (f,l),(lo,hi) in switch.items():
   for prev,(x,y) in d.items():
    z=int(prev!=0 and prev!=f);aa=x+lo+z;bb=y+hi+z
    if l in nxt:aa=min(aa,nxt[l][0]);bb=max(bb,nxt[l][1])
    nxt[l]=(aa,bb)
  d=nxt
  low=min(x for x,y in d.values());high=max(y for x,y in d.values())
  f=1 if a else -1;l=-1 if b else 1
  ns+=int(bool(was) and was!=f)+int(f!=l);was=l
  if not (a and b):
   np+=int(bool(was_p) and was_p!=l);was_p=l
  assert low<=ns<=high and np<=low
  for k,R in F.items():
   for j,v in enumerate((high,low,ns,np)):
    if v>=k and R[j] is None:R[j]=t
 return F
def run():
 p=Path(sys.argv[1]);b=(p/'manifest.json').read_bytes()
 assert hashlib.sha256(b).hexdigest()=="d4a1b04b7b8ed767a776606894104e10c7d3e8dbf2acce8b2e1e1eb99b09c8a7"
 m=json.loads(b);assert len(m)==384
 out=defaultdict(Counter)
 for k,x in m.items():
  f=p/(k+'.json')
  if not f.exists():continue
  z=f.read_bytes();assert x['valid'] and hashlib.sha256(z).hexdigest()==x['sha256']
  assert k[:4] in ('2019','2020','2021')
  rows=json.loads(z)
  for step in (1,100):
   groups=defaultdict(lambda:[0,0])
   for _,t,v,_ in rows:groups[t//step*step+step-1][int(v<0)]+=1
   mixed=sum(bool(a and b) for a,b in groups.values())
   for j,(poss,cert,sort,pure) in analyze(groups).items():
    c=out[f'{k[:4]}:{step}:{j}'];c['windows']+=1;c['mixed_groups']+=mixed
    c['possible']+=poss is not None;c['certified']+=cert is not None
    c['possible_before_cert']+=poss is not None and (cert is None or poss<cert)
    c['sort_before_cert']+=sort is not None and (cert is None or sort<cert)
    c['pure_same']+=cert is not None and pure==cert
    c['pure_later']+=cert is not None and pure is not None and pure>cert
    c['pure_missing']+=cert is not None and pure is None
 assert sum(v['windows'] for k,v in out.items() if k.endswith(':1:3'))==282
 print(json.dumps(out,indent=2))
if __name__=="__main__":run()
