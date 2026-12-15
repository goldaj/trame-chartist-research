from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
H=3600;D=24*H
def read(yr,expected):
 f=Path(sys.argv[1])/f'USDJPY-M1-{yr}.zip'; sha=hashlib.sha256(f.read_bytes()).hexdigest()
 assert sha==expected
 EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
 start=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
 clk={};minutes=set();prev=-1;excluded=0;seen={};duplicates=0;reversals=0;maxnew=-1
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  names=[n for n in z.namelist() if n.endswith('.csv')];assert len(names)==1
  with z.open(names[0]) as r:
   for row in csv.reader(TextIOWrapper(r),delimiter=';'):
    assert len(row)==6
    t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
    if not start<=t<stop:excluded+=1;continue
    assert t%60==0
    reversals+=int(t<prev)
    prev=t
    if t in seen:
     assert tuple(row[1:])==seen[t];duplicates+=1;continue
    assert t>maxnew
    maxnew=t;seen[t]=tuple(row[1:])
    minutes.add(t);clk[t]=float(row[4]);assert clk[t]>0
 
 hist=Counter(t//H for t in clk)
 hourly=list(range(start+H,stop,H))
 h={t:clk[t-60] for t in hourly if hist[t//H-1]==60}
 days=[date(yr,1,1)+timedelta(days=k) for k in range((date(yr+1,1,1)-date(yr,1,1)).days) if (date(yr,1,1)+timedelta(days=k)).weekday()<5]
 pools={}
 for key,zone,hour in [('NY',NY,16),('TK',ZoneInfo('Asia/Tokyo'),17)]:
  anchors=[int(datetime.combine(d,time(hour),tzinfo=zone).timestamp()) for d in days]
  a={t:clk[t-60] for t in anchors if all(t-i*60 in clk for i in range(1,6))}
  pools[key]=(anchors,a)
 quality[str(yr)]=dict(sha256=sha, unique_minutes=len(clk), exact_duplicates=duplicates, reversals=reversals, excluded_outside_utc_year=excluded)
 return {'H1':(hourly,h),**pools},minutes
quality={}
Y=2021
pools,minutes = read(Y,'604d3eab8975be93004cdb7161aaafb24dab320136b61c7f686ab9b059babc81')
def series(freq):
 grid,pool=pools[freq]; out={}
 for j in range(10,len(grid)-1):
  z=grid[j-10:j+2]
  if all(t in pool for t in z):
   a,b=z[-2:];out[a//D,b//D]=(a,b,pool[a],pool[b])
 return out
a,b=series('TK'),series('NY')
keys=sorted(a.keys()&b.keys());assert len(keys)==206
out={}
def add(group,d,zero,opp,dom):
 z=out.setdefault(group,dict(n=0,disagree=0,zero=0,nonzero_disagree=0,opposed=0,opposed_and_disagree=0,dominant=0,dominant_broken=0))
 z['n']+=1;z['disagree']+=int(d);z['zero']+=int(zero);z['nonzero_disagree']+=int(d and not zero)
 z['opposed']+=int(opp);z['opposed_and_disagree']+=int(opp and d);z['dominant']+=int(dom)
 z['dominant_broken']+=int(dom and d)
for k in keys:
 t0,t1,x0,x1=a[k];n0,n1,y0,y1=b[k]
 assert t0<n0<t1<n1
 q=np.log(np.array([x0,y0,x1,y1]))
 L,C,R=np.diff(q)
 ar=q[2]-q[0];br=q[3]-q[1]
 assert abs(ar-(L+C))<1e-14 and abs(br-(C+R))<1e-14
 d=(ar>0)!=(br>0);zero=(ar==0 or br==0);opp=L*R<0;dom=abs(C)>max(abs(L),abs(R))
 assert not(dom and d)
 add('all',d,zero,opp,dom)
 if t1-t0==D and n1-n0==D:
  add('equal_24h',d,zero,opp,dom)
  if all(t in minutes for t in range(t0-60,n1,60)):add('full_minute_union',d,zero,opp,dom)
 else:add('other_duration',d,zero,opp,dom)
assert out['all']['disagree']==88
print(json.dumps(dict(metrics=out,quality=quality),indent=2))
