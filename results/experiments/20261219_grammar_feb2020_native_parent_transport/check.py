import csv,json,sys
from decimal import Decimal as D
from datetime import datetime,timezone
from collections import Counter
from pathlib import Path
p=Path(sys.argv[1])
s=int(datetime(2020,2,3,tzinfo=timezone.utc).timestamp())
cols="open high low close volume".split()
def read(names):
 result={}
 n=Counter()
 for name in names:
  f=p/(name+".json")
  if not f.exists():
   n["missing_file"]+=1
   continue
  try: a=json.loads(f.read_text())["data"];assert a["pair"]=="BTC/USD"
  except (ValueError,KeyError,AssertionError): n["invalid_file"]+=1;continue
  for r in a["ohlc"]:
   t=int(r["timestamp"])
   if not s<=t<s+86400:
    n["outside_day"]+=1;continue
   v=tuple(D(r[k]) for k in cols)
   if t in result: n["identical" if result[t]==v else "conflicting"]+=1
   else: result[t]=v
 return result,n
h,hh=read(["h"]);m,mm=read(["a","b"])
print("records",len(h),str(hh),len(m),str(mm))
if hh["conflicting"] or mm["conflicting"]: sys.exit("conflicting duplicate")
def contacts(high,low,o):
 return int(high>=o*D("1.001"))+2*int(low<=o*D("0.999"))
def first(a):
 for z in a:
  if z: return {z} if z in (1,2) else {1,2}
 return {0}
def reconstruct(a,j,parent):
 out=set()
 for x in range(4):
  b=a[:j]+[x]+a[j+1:]
  total=0
  for y in b:total|=y
  if parent is None or total==parent: out |= first(b)
 return out
def mark(n,k,out,truth):
 n[k+"_cases"]+=1
 n[k+"_reject"]+=not out
 n[k+"_ambig"]+=len(out)>1
 n[k+"_truth_eliminated"]+=not truth<=out
 n[k+"_false_single"]+=len(out)==1 and out.isdisjoint(truth)
n=Counter()
for i in range(24):
 t=s+i*3600; ch=[m.get(t+j*60) for j in range(60)]
 if t not in h: n["no_hour"]+=1
 n["missing_minutes"]+=ch.count(None)
 if t not in h or None in ch:n["hour_incomplete"]+=1;continue
 agg=(ch[0][0],max(a[1] for a in ch),min(a[2] for a in ch),ch[-1][3],sum(a[4] for a in ch))
 pv=h[t]
 if agg!=pv:
  n["hour_disagrees"]+=1
  for k,x,y in zip(cols,agg,pv):n["disagree_"+k]+=x!=y
  continue
 n["coherent_hours"]+=1
 a=[contacts(x[1],x[2],pv[0]) for x in ch]
 true=first(a)
 for j in range(60):
  mark(n,"absent",reconstruct(a,j,None),true)
  mark(n,"true",reconstruct(a,j,contacts(pv[1],pv[2],pv[0])),true)
  if i and t-3600 in h:
   q=h[t-3600]
   mark(n,"prev",reconstruct(a,j,contacts(q[1],q[2],pv[0])),true)
  if not j:
   mark(n,"anchor_known",reconstruct(a,j,contacts(pv[1],pv[2],pv[0])),true)
   mark(n,"anchor_not_certified",{0,1,2},true)
print(json.dumps(n,sort_keys=True))
