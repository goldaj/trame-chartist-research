import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=float(np.log(float(row[4])/float(row[1])))
 return out
from collections import Counter
import datetime
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[4])


from math import gcd
S={};last=None;previous=None;states=[[[],[]],[[],[]]]
for k in sorted(btc.keys()&eth.keys()):
 if last is None or k-last!=3600 or k==1609459200:
  previous=None;states=[[[],[]],[[],[]]]
 row=np.sign([btc[k],eth[k]]).astype(int);z=[]
 for which,sg in enumerate([1,-1]):
  pul=[False,False] if previous is None else list((row==sg)&(previous!=sg))
  hist=states[which]
  for j,go in enumerate(pul):
   if go:hist[j].append(k//3600);hist[j]=hist[j][-3:]
  p=[]
  for h in hist:
   if len(h)<3:p.append(0);continue
   n=h[-1]-h[-2]
   p.append(n if n==h[-2]-h[-3] and k//3600-h[-1]<=n else 0)
  a,b=p;r=bool(a and b and 3*min(a,b)==2*max(a,b))
  phase=r and (hist[0][-1]-hist[1][-1])%gcd(a,b)==0
  z.append([r,phase,phase and all(pul),all(pul)])
 S[k]=np.array(z,dtype=bool);previous=row;last=k
f=Path(sys.argv[5]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f);t=z['t'];assert (t<1640995200).all() and (np.diff(t)>0).all()
O=t-3600;y=z['y'].astype(bool);p=z['cut'];prior=z['prior'];b=p>prior
a=np.array([S.get(int(o)-7200,np.zeros((2,4),bool)) for o in O]);common=np.array([(int(o)-7200) in S for o in O])
out={}
for Y,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 m=(O>=lo)&(O<hi);err=b!=y
 N=[np.sum(m&(y==j)) for j in [0,1]];w=np.where(y,50/N[1],50/N[0]);base=100-w[m&err].sum()
 arms={}
 for name,W in list(zip(['positive','negative'],[a[:,0,:],a[:,1,:]]))+[('union',a.any(1))]:
  arms[name]={}
  for j,l in enumerate(['ratio','compatible','meets','coincident']):
   mask=W[:,j]&m;f=mask&err
   arms[name][l]=dict(n=int(mask.sum()),errors=int(f.sum()),ceiling=float(base+w[f].sum()))
 out[Y]=dict(n=int(m.sum()),supported=int((m&common).sum()),base=base,arms=arms)
print(json.dumps(dict(metrics=out,pins=pins)))
