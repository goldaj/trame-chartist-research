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

monthly={}
signs={}
for start,end in dates:
    r=[100*(y-x) for x,y in zip(real[start],real[end])]
    z=c(r);m=end[:7]
    h=monthly.setdefault(m,Counter())
    h['n']+=1
    h['raw_opp']+=int(z*r[1]<0)
    h['cert_opp']+=int(z*r[1]<0 and abs(z)>2 and abs(r[1])>1)
    h['ten_cert']+=int(abs(r[1])>1)
    s=signs.setdefault(m,[0,0]);s[0]+=int(z>2);s[1]+=int(z< -2)
out={}
for f in ('raw_opp','cert_opp','ten_cert','n'):
 c0={m:h[f] for m,h in monthly.items()}
 n=sum(c0.values());peak=max(c0,key=c0.get)
 out[f]={'total':n,'active_months':sum(v>0 for v in c0.values()),'concentration': c0[peak]/n,'effective_months':n*n/sum(v*v for v in c0.values()),'peak':peak,'peak_count':c0[peak],
 'rest_per_transition':(n-c0[peak])/(len(dates)-monthly[peak]['n'])}
dom=[sg(up-dn) if (up+dn)>0 else 0 for up,dn in signs.values()]
print(json.dumps(dict(total=len(dates),monthly={m:dict(h) for m,h in monthly.items()},stats=out,adjacent_months_both_dominant=sum(a*b!=0 for a,b in zip(dom,dom[1:])),direction_month_inversions=sum(a*b<0 for a,b in zip(dom,dom[1:])),pins=pins)))
