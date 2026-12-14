import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
from decimal import Decimal
import numpy as np
R=Path(sys.argv[1]); A=1609459200;E=1640995200
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert hash(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (t%3600==0).all() and (np.diff(t)>0).all()
y=z['y'].astype(bool);cut=z['cut']>z['prior']; O=t-3600
X={};pins=[];reject=0
for f in sorted((R/'pegstress_sources').glob('USDCUSDT-1h-2021-??.zip')):
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
 pins.append([n,h])
 with zipfile.ZipFile(f) as q:
   for row in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
      if row[0]=='open_time':continue
      u=int(row[0]); end=int(row[6])
      if not(A*1000<=u<E*1000 and u%3600000==0 and end-u==3599999):reject+=1;continue
      op,hi,lo,cl=map(Decimal,row[1:5]);qty,buy=map(Decimal,(row[7],row[10]))
      if not(0<lo<=min(op,cl)<=max(op,cl)<=hi and qty>0 and 0<=buy<=qty):reject+=1;continue
      assert u//1000 not in X
      X[u//1000]=(cl-1,2*buy/qty-1,cl-op)
assert len(pins)==12
test=O>=A
sign=lambda x:int(x>0)-int(x<0)
M=np.zeros(len(y),bool);W=np.zeros((len(y),4),np.int8);cnt=0
for i,o in enumerate(O):
  a=int(o)-7200
  if not(test[i] and a in X and a-3600 in X):continue
  cnt+=1;d,q,x=X[a];l=X[a-3600][1]
  assert a+3600<=o-3600
  if d*q<0:M[i]=True;W[i]=[sign(q),-sign(q),sign(x),sign(l)]
def ba(p,m):return sum(float(np.mean(p[m&(y==c)]==c)) for c in (0,1))/2
out=dict(n=int(test.sum()),available=cnt,gate=int(M.sum()),ref=ba(cut,test),global_ref=ba(cut,np.ones_like(test)),rejected=reject,source_pins=pins,arms={})
for j,k in enumerate(['toward','inverse','same_return','old_flow']):
   a=M&(W[:,j]!=0);p=np.where(a,W[:,j]>0,cut);rp=(p==y)&(cut!=y);dm=(p!=y)&(cut==y)
   out['arms'][k]=dict(n=int(a.sum()),changed=int((p!=cut).sum()),rep=int(rp.sum()),harm=int(dm.sum()),ba=ba(p,test),ceiling=ba(np.where(rp,y,cut),np.ones_like(test)))
ARTIFACT=(t,cut,y,M,W[:,0]>0)
