from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import date
from decimal import Decimal
import sys,hashlib,json
import numpy as np
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
go=['116ac7bd9d93fceaa6dd2a671d069a4c8d67e7f08e75966cebea12c4da253268','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004']
rows={}
for p,y,h in zip(map(Path,sys.argv[1:]),(2020,2021),go):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 for q in ET.parse(p).getroot().iter():
  if not q.tag.endswith('}properties'):continue
  t=date.fromisoformat(q.findtext('{'+NS+'}NEW_DATE')[:10])
  assert t.year==y
  if t>=date(2021,12,6):continue
  v=[q.findtext('{'+NS+'}TC_'+str(m)+'YEAR') for m in (5,10,30)]
  if not all(v):continue
  a=[Decimal(z)*100 for z in v];assert all(x==int(x) for x in a)
  assert t not in rows;rows[t]=list(map(int,a))
R=np.diff(np.array([rows[k] for k in sorted(rows)]),axis=0)
pairs=((0,1),(1,2),(2,0));out={}
for ph in range(7):
 C=np.zeros((4,4),int)
 la=[0,0,0];lp=[0,0,0];all0=0
 for t,real in enumerate(R):
  keep=[t==0 or t%7!=(ph+2*i)%7 for i in range(3)]
  if all(keep):all0=t
  for i,s in enumerate(keep):
   if s:la[i]=t
  view=[]; truth=[]
  for k,(i,j) in enumerate(pairs):
    if keep[i] and keep[j]:lp[k]=t
    truth.append(np.sign(real[i]-real[j]))
    d=[R[lp[k],i]-R[lp[k],j],R[la[i],i]-R[la[j],j],R[all0,i]-R[all0,j],
       real[i]-real[j] if keep[i] and keep[j] else 0]
    view.append(np.sign(d))
  q=np.array(view).T; val=q!=0
  C+=np.stack([val.sum(axis=1),(val&(q!=truth)).sum(axis=1),(q==1).all(axis=1)|(q==-1).all(axis=1),(~val).any(axis=1)],axis=1)
 assert not C[1:,2].any() and C[3,1]==0
 out[ph]=C.tolist()
print(json.dumps(dict(dates=len(rows),differences=len(R),views=['pairwise_last_common','latest_per_tenor','last_simultaneous_all','current_guard'],
 columns=['strict_edges','contradictions','cycles','missing_or_tied_pair'],phase=out,total=np.sum(list(out.values()),axis=0).tolist()),indent=2))
