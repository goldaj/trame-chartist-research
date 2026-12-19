from itertools import product
from collections import Counter
import json

def joint(bits):
 a=next((i for i,x in enumerate(bits) if x&1),len(bits))
 b=next((i for i,x in enumerate(bits) if x&2),len(bits))
 if a==b:return 0 if a==len(bits) else 5
 if a==len(bits):return 2
 if b==len(bits):return 1
 return 3 if a<b else 4

projection=({0},{1},{2},{1},{2},{1,2})
def first(bits):
 f=next((x for x in bits if x),0)
 return {1,2} if f==3 else {f}

def union(bits):
 v=0
 for a in bits:v|=a
 return v

def alternatives(observed,mask,parent=None):
 rich=set(); plain=set();bits=list(observed)
 for values in product(range(4),repeat=len(mask)):
  for k,v in zip(mask,values): bits[k]=v
  if parent is not None and union(bits)!=parent:continue
  rich.add(joint(bits));plain |= first(bits)
 return rich,plain

def masked(bits,mask):
 return tuple(None if j in mask else x for j,x in enumerate(bits))

import sys
import datetime as dt
from pathlib import Path
from decimal import Decimal as D
P=Path(sys.argv[1])
cols=("open","high","low","close","volume")
def read(roots):
 result={}; n=Counter(); conflict=set()
 for path in roots:
  if not path.exists(): n["missing_file"]+=1; continue
  try:d=json.loads(path.read_text())["data"];assert d["pair"]=="BTC/USD"
  except (ValueError,KeyError,AssertionError):n["invalid_file"]+=1;continue
  for r in d["ohlc"]:
   t=int(r["timestamp"]); v=tuple(D(r[k]) for k in cols)
   if t in result: 
    n["duplicate"]+=1
    if result[t]!=v: conflict.add(t)
   else:result[t]=v
 for t in conflict:del result[t]
 n["conflict"]=len(conflict)
 return result,n

for day in ("2019-08-12","2020-02-04"):
 p=P/day;start=int(dt.datetime.fromisoformat(day).replace(tzinfo=dt.timezone.utc).timestamp())
 h,a=read([p/"h.json"]);m,b=read([p/"a.json",p/"b.json"])
 n=Counter(); by={k:Counter() for k in ("adjacent","apart")}
 for i in range(24):
  t=start+i*3600; rows=[m.get(t+j*60) for j in range(60)]
  n["missing_h"]+=t not in h;n["missing_m"]+=rows.count(None)
  if t not in h or None in rows:continue
  exact=(rows[0][0],max(r[1] for r in rows),min(r[2] for r in rows),rows[-1][3],sum(r[4] for r in rows))
  if exact!=h[t]:
   n["mismatch"]+=1
   for k,x,y in zip(cols,exact,h[t]):n["mismatch_"+k]+=x!=y
   continue
  n["coherent"]+=1
  o,hi,lo,_,_=h[t]
  def hit(high,low):return int(high>=o*D("1.002"))+2*int(low<=o*D("0.998"))
  bits=tuple(hit(max(r[1] for r in rows[j:j+10]),min(r[2] for r in rows[j:j+10])) for j in range(0,60,10))
  truth=joint(bits);n["true_class_"+str(truth)]+=1
  parent=hit(hi,lo)
  for label,masks in (("adjacent",[(j,j+1) for j in range(5)]),("apart",[(j,j+3) for j in range(3)])):
   c=by[label]
   for mask in masks:
    x=masked(bits,mask)
    a0,b0=alternatives(x,mask)
    a1,b1=alternatives(x,mask,parent)
    c["cases"]+=1;c["truth_lost"]+=truth not in a0 or truth not in a1
    c["projection_mismatch"]+=(set().union(*(projection[z] for z in a0))!=b0 or set().union(*(projection[z] for z in a1))!=b1)
    c["rich_shrink"]+=a1<a0;c["plain_shrink"]+=b1<b0
    c["plain_fixed_rich_ambiguous"]+=len(b0)==1 and len(a0)>1
    c["parent_plain_fixed_rich_ambiguous"]+=len(b1)==1 and len(a1)>1
    c["rich_ambiguous"]+=len(a0)>1;c["parent_rich_ambiguous"]+=len(a1)>1
 print(day,json.dumps([a,b,n,by],sort_keys=True))
