import csv,hashlib, json, math, sys
from pathlib import Path
from xml.etree import ElementTree as X
import numpy as np
Q,R,V=map(Path,sys.argv[1:4])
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
   out[d]=[float(i.text) for i in v];N[y][0]+=1
 return out,N
real,rn=rate(Q,'real','TC'); nominal,nn=rate(R,'yield','BC')
with V.open() as f:B={k:float(v) for k,v in csv.reader(f)}
assert min(B)>= '2017-01-01' and max(B)<'2022-01-01'
pins['VXTLT']=hashlib.sha256(V.read_bytes()).hexdigest()
t=sorted(real.keys()&nominal.keys()&B.keys());u,v,w=[{j:i for i,j in enumerate(sorted(k))} for k in (real,nominal,B)]
consecutive=[(i,j) for i,j in zip(t[:-1],t[1:]) if all(m[j]==m[i]+1 for m in (u,v,w))]
raw=np.array([[real[j][1]-real[i][1],nominal[j][1]-nominal[i][1],math.log(B[j]/B[i])] for i,j in consecutive])
print(json.dumps(dict(real_by_year=rn,nominal_by_year=nn,matched=len(t),valid_transitions=len(raw),opposite_real_nominal=int(sum(raw[:,0]*raw[:,1]<0)),opposite_real_bond_vol=int(sum(raw[:,0]*raw[:,2]<0)),correlations=np.corrcoef(raw.T).tolist(),pins=pins)))
