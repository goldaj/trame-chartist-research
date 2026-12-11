"""Produce locked, causal refill features. No labels read in this module."""
import csv,gzip,json,sys
from bisect import bisect_left
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from decimal import Decimal
from itertools import groupby
from math import log1p
from pathlib import Path
from research.token_grammar import h1_first_directional_quote_pilot_1336 as prime
from research.trame_parallel import valid_quote_refill_equal_age as eq

PINS={"2020-02-01":"f2244ac669283db004c612917f0d893a43bf647be6b738d0178d904037ee68b8","2021-02-01":"8b7e0871abb82585d61daf555cd983ffd348357abe369f7ffb6c6177c8aec3d6","2020-05-01":"1c8fe307b99965551b82b85124ab09d4ad41b89623654518b2b0846b2d98ef5f","2021-05-01":"36d30548625b516d1e586249d0a936313f08efefb836d8391ed53e50fd2b337a","2020-08-01":"ac3c3f389594bec0b4703c15949faea12e72a38e8eb31ae808fc882b8263cb57","2021-08-01":"6b43fa73a1271716bf9eb0bdebc10030079daf89521f44aadcb73c64e4cd1f5b","2020-12-01":"29fad277885589ff13540ed6e00aaee2a1b5f0cea62ef9907cbecadbb1516cf3","2021-12-01":"7bcb6087b108cfb05364f5d313b5402d24625ab94ed8a263f76048940d60c2d9"}
S=eq.S; AGE=eq.AGE

def events(side,gap):
 prev=arm=None
 for t,group in groupby(side,key=lambda row:row[0]):
  packet=list(group); p,q=packet[0][1:]; sure=len(packet)==1 and p is not None
  if arm is not None:
   a,ap,base=arm
   if prev is None or t-prev[0]>gap: res="unknown"
   elif t==a+AGE: res="unknown"
   elif t>a+AGE: res="expired"
   elif not sure: res="unknown"
   elif p!=ap: res="displaced"
   elif q>=base: res="refill"
   else: res=None
   if res:
    yield a,t,res
    arm=None
  if sure and prev is not None and arm is None:
   t0,p0,q0=prev
   if t-t0<=gap and p==p0 and 2*q<=q0:
    arm=(t,p,q0)
  prev=(t,p,q) if sure else None
 if arm is not None:
  yield arm[0],sys.maxsize,"unknown"

def slice_counts(episodes,keys,left,right):
 lo=bisect_left(keys,left)
 hi=bisect_left(keys,right-AGE)
 return Counter(res if proved<right else "unknown" for _,proved,res in episodes[lo:hi])

def read_side(file):
 sides=[[],[]]
 with gzip.open(file,"rt") as f:
  for row in csv.DictReader(f):
   b,a,p,q=[Decimal(row[k]) for k in ("bid_price","ask_price","bid_amount","ask_amount")]
   t=int(row["local_timestamp"]); ok=0<b<a and min(p,q)>0
   sides[0].append((t,b if ok else None,p));sides[1].append((t,a if ok else None,q))
 return sides

def one_date(day,file):
 quotes=prime.read_quotes(file);seq=read_side(file); eq.check()
 start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
 assert start*S<=int(quotes[0][0])<=int(quotes[0][-1])<(start+86400)*S
 es={g:[list(events(x,g*S)) for x in seq] for g in (30,5)}
 ks={g:[[u[0] for u in side] for side in y] for g,y in es.items()}
 out=[]; physical=0
 for h in range(4,24):
  origin=start+h*3600; bylag={}
  for lag in (300,10800):
   right=(origin-lag)*S; left=right-900*S
   feat=prime.feat(quotes,left,right)
   if feat is None:continue
   bylag[lag]={}
   for g in (30,5):
    counters=[slice_counts(y,k,left,right) for y,k in zip(es[g],ks[g])]
    if h in (4,23):
     for i,side in enumerate(seq):
      expected=Counter(r for a,r in eq.parse(side,g*S,right) if left<=a and a+AGE<right)
      assert counters[i]==expected
    n=[sum(c.values()) for c in counters];u=[c["unknown"] for c in counters];r=[c["refill"] for c in counters]
    ra=[(j+.5)/(k-w+1) for j,k,w in zip(r,n,u)]
    bylag[lag][g]={"control":feat[:3]+[log1p(x) for x in n+u],"delta":ra[0]-ra[1],"n":n,"u":u,"r":r}
  if len(bylag)==2:
   out.append((origin,bylag));physical+=1
 return dict(date=day,physical=physical,opportunities=out)

def extract(cache,days):
 assert set(days)<=set(PINS)
 cache.mkdir(exist_ok=True,parents=True)
 prime.PIN=PINS
 with ThreadPoolExecutor(max_workers=4) as ex:
  files=list(ex.map(lambda date:prime.get(cache,date),days))
 return [one_date(d,f) for d,f in zip(days,files)]

def aggregates(rows):
 return {x["date"]:dict(physical=x["physical"],arm_totals={str(g):sum(sum(v[300][g]["n"]) for _,v in x["opportunities"]) for g in (30,5)},
         unresolved_origins={str(g):sum(any(n==u for n,u in zip(v[300][g]["n"],v[300][g]["u"])) for _,v in x["opportunities"]) for g in (30,5)}) for x in rows}
if __name__=="__main__":
 rows=extract(Path(sys.argv[1]),sorted(set(sys.argv[3:]) or PINS))
 target=Path(sys.argv[2]);target.write_text(json.dumps(rows,sort_keys=True))
 print(json.dumps(aggregates(rows),sort_keys=True))
