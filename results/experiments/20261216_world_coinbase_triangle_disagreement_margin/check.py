from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from math import log,isfinite
import json
PINS={"2020-03-09":{"ETH-BTC":"36639a265b850c9c996aad207a2966c4e79a03496203df4f01ffdcb305f5f1f9","ETH-USD":"f3ce717847119708c6260c9aabc41e7af6f1550727d3ee77f3f76394b9b7e2ed","BTC-USD":"3ac373aa1a1c788ec256cd7a836d54f520988097a40542b16114e0d90a5c37cb"},"2021-08-02":{"ETH-BTC":"1f3ebd250938077f8b76daf5f8239fff181f3917ad40257408275cd5abe56051","ETH-USD":"5679cbdbd7d1f332dbeb46cee97a11998674f71aced698df91f9ef858b61269a","BTC-USD":"780da550d6400755378314ffffef9e57f72c13651fb5a6585fd4d139b87294f3"}}
def sign(x):
 return int(x>1e-8)-int(x< -1e-8)
root=Path("world_coinbase_triangle_scale"); out={}
for d,s in PINS.items():
 t0=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
 t1=t0+168*3600
 x={}
 for p,sha in s.items():
  b=(root/f"{p}_{d}.json").read_bytes()
  assert sha256(b).hexdigest()==sha
  rec={}
  for t,l,h,o,c,v in json.loads(b):
   if not t0<=t<t1: continue
   assert t%3600==0 and t not in rec and all(isfinite(q) for q in (l,h,o,c,v))
   assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   rec[t]=(l,h,c)
  assert len(rec)==168
  x[p]=rec
 a,b,c=(x[p] for p in ("ETH-BTC","ETH-USD","BTC-USD"))
 same=sorted(set(a)&set(b)&set(c))
 inside=overlap=0
 for t in same:
  lo,hi,_=a[t]; u,v,cl=b[t]; w,z,bc=c[t]
  inside+=lo<=cl/bc<=hi
  overlap+=max(lo,u/z)<=min(hi,v/w)
 r={"hours":len(same),"synthetic_close_inside":inside,"range_overlap":overlap}
 def pair(t,h,delay):
  q=t-h
  return (1e4*log(a[t][2]/a[q][2]),
   1e4*(log(b[t][2]/b[q][2])-log(c[t-delay][2]/c[q-delay][2])))
 for nh in (1,24):
  h=3600*nh
  eligible=[t for t in same if t-h in a and t-3600 in c and t-h-3600 in c]
  for dlay in (0,3600):
   vw=[pair(t,h,dlay) for t in eligible]
   z={}
   for cutoff in (0,1,3,10):
    near=[min(abs(q),abs(s))<=cutoff+1e-8 for q,s in vw]
    diff=[sign(q)!=sign(s) for q,s in vw]
    z[cutoff]=dict(near=sum(near),near_disagree=sum(u and v for u,v in zip(near,diff)),
      far=len(vw)-sum(near),far_disagree=sum(not u and v for u,v in zip(near,diff)))
   r[f"H{nh}_delay{dlay}"]=z
 out[d]=r
print(json.dumps(out,indent=2))
