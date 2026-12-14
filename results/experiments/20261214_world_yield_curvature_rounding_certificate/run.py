import csv,hashlib, json, math, sys
from pathlib import Path
from xml.etree import ElementTree as X
from decimal import Decimal as D
from collections import Counter
Q,R=map(Path,sys.argv[1:3])
A='2021-12-06'; pins={}
def rate(dir,n,tag):
 out={}; N={}
 for y in range(2017,2022):
  f=dir/f'{n}-{y}.xml';pins[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
  doc=X.parse(f); title=doc.getroot().find('{*}title').text
  assert title==('DailyTreasuryRealYieldCurveRateData' if n=='real' else 'DailyTreasuryYieldCurveRateData')
  N[y]=[0,0]
  for p in doc.findall('.//{*}properties'):
   d=p.find('{*}NEW_DATE').text[:10]; assert d[:4]==str(y) and '2017-01-01'<=d<'2022-01-01'
   if d>=A:continue
   v=[p.find('{*}'+tag+'_'+str(t)+'YEAR') for t in (5,10,30)]
   if any(i is None or i.text is None for i in v):N[y][1]+=1;continue
   assert d not in out
   out[d]=[D(i.text) for i in v];N[y][0]+=1
 return out,N

real,rn=rate(Q,'real','TC'); nominal,nn=rate(R,'yield','BC')
t=sorted(real.keys()&nominal.keys());u,v=[{j:i for i,j in enumerate(sorted(k))} for k in (real,nominal)]
dates=[(i,j) for i,j in zip(t[:-1],t[1:]) if all(m[j]==m[i]+1 for m in (u,v))]
def c(s):return s[1]-(D('.8')*s[0]+D('.2')*s[2])
def sg(x):return int(x>0)-int(x<0)
record={n:Counter() for n in ('real','nominal','nominal_minus_real')}
for a,b in dates:
    r=[100*(y-x) for x,y in zip(real[a],real[b])]
    n=[100*(y-x) for x,y in zip(nominal[a],nominal[b])]
    m=[y-x for x,y in zip(r,n)]
    assert c(r)+c(m)==c(n)
    for name,q in [('real',r),('nominal',n),('nominal_minus_real',m)]:
      z=c(q);s=sg(z);b=record[name]
      scale=2 if name=='nominal_minus_real' else 1
      rz=2*scale
      b['strict_curvature']+=int(s!=0)
      b['certified_curvature']+=int(abs(z)>rz)
      for tag,cmp,rc in [('ten_year',q[1],scale),('slope',q[2]-q[0],2*scale)]:
        b[tag+'_strict_opposition']+=int(s*sg(cmp)<0)
        b[tag+'_joint_certified']+=int(abs(z)>rz and abs(cmp)>rc)
        b[tag+'_certified_opposition']+=int(s*sg(cmp)<0 and abs(z)>rz and abs(cmp)>rc)
print(json.dumps(dict(real_by_year=rn,nominal_by_year=nn,matched=len(t),transitions=len(dates),curves={k:dict(v) for k,v in record.items()},pins=pins)))
