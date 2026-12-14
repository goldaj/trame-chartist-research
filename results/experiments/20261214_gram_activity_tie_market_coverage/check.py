import sys,hashlib
from pathlib import Path
from collections import Counter
import json
f=Path(sys.argv[1]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ecf2d49b2de59bf6fa53685f0501abda12d216f5821fc848b6519958e8628ee2"
bank={}
sgn=lambda d:(d>0)-(d<0)
for l in f.read_text().splitlines():
 t,o,_,_,c,_,n=l.split(',');t=int(t)
 assert t<1640995200 and t%3600==0 and t not in bank
 bank[t]=(int(n),sgn(float(c)-float(o)))
out={}
for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 C=Counter()
 for t in range(a,b,3600):
  ks=list(range(t-12*3600,t,3600))
  if any(k not in bank for k in ks):C['gaps']+=1;continue
  rows=[bank[k] for k in ks]
  val=sorted((r[0] for r in rows),reverse=True)[5]
  base=sum(y for n,y in rows if n>val)
  tie=[y for n,y in rows if n==val];k=6-sum(n>val for n,y in rows)
  q=sorted(tie)
  low=base+sum(q[:k]);high=base+sum(q[-k:])
  C['n']+=1;C['tied']+=k<len(tie)
  C['ambiguous']+=sgn(low)!=sgn(high)
  C['first_last']+=sgn(base+sum(tie[:k]))!=sgn(base+sum(tie[-k:]))
 out[yr]=dict(C)
print(json.dumps(out))
