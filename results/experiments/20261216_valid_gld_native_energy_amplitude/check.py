import csv,sys,json
from pathlib import Path
from hashlib import sha256
import numpy as np
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="5698867fe351d57961b8aca3fd6ec5bb00ee55c0feb6e7faa79b92d96051653e"
dates=[];px=[]
for r in csv.DictReader(raw.decode().splitlines()):
 d=np.datetime64(r["session"])
 assert np.datetime64("2004-01-01")<=d<np.datetime64("2022-01-01") and d.astype(object).weekday()<5
 dates.append(d);px.append(float(r["close"]))
d=np.array(dates);p=np.log(px);m=np.diff(d).astype(int);assert np.all(m>0)
r=np.abs(np.diff(p));i=np.arange(49,len(d)-1)
i=i[np.all(m[i[:,None]-np.arange(49,-1,-1)]<=5,axis=1)]
t=d[i+1];o=d[i]
v=r[i[:,None]-np.arange(49,1,-1)[None,:]]
assert v.shape[1]==48 and np.all(d[i-1]<o)
med=np.median(v[:,-24:],axis=1);previous=np.median(v[:,:24],axis=1)
assert (med>0).all() and (previous>0).all()
A=r[i]/med
X=np.digitize(med/previous,[.8,1.25])
L=v[:,-24:];hh=(L**2).sum(1)/L.sum(1)**2
def run(ix,x,y,on,train):
 hist=np.ones((9,4));np.add.at(hist,(x[train],y[train]),1)
 P=[];ptr=0
 for n,j in enumerate(ix):
  while on and ptr<n and i[ix[ptr]]+2<=i[j]:
   k=ix[ptr];assert t[k]<o[j]
   hist[x[k],y[k]]+=1;ptr+=1
  h=hist[x[j]];P.append(h/h.sum())
 return np.array(P),ptr
out={}
specs=[("long_2015_18",None,"2015-01-01","2015-01-01","2019-01-01"),
       ("long_2019_21",None,"2015-01-01","2019-01-01","2022-01-01"),
       ("long_2019",None,"2015-01-01","2019-01-01","2020-01-01"),
       ("long_2020_21",None,"2015-01-01","2020-01-01","2022-01-01"),
       ("recent_2019","2017-01-01","2019-01-01","2019-01-01","2020-01-01"),
       ("recent_2020_21","2017-01-01","2019-01-01","2020-01-01","2022-01-01")]
for tag,lo,hi,a,b in specs:
 train=(t<np.datetime64(hi))
 if lo is not None: train &=o>=np.datetime64(lo)
 edge=np.quantile(A[train],[.25,.5,.75]);Y=np.digitize(A,edge)
 Z=np.digitize(hh,np.quantile(hh[train],[1/3,2/3]))
 states={"ratio":X,"concentration":3*X+Z}
 ix=np.flatnonzero((o>=np.datetime64(a))&(t<np.datetime64(b)))
 assert np.all(t[train]<o[ix].min())
 E=Y[ix,None]<=np.arange(3)[None,:]
 arm={}
 for key,x in states.items():
  for on in (False,True):
   P,C=run(ix,x,Y,on,train)
   W=Y.copy();mid=len(ix)//2;W[ix[mid:]]=(W[ix[mid:]]+1)%4
   np.testing.assert_equal(P[:mid+2],run(ix,x,W,on,train)[0][:mid+2])
   arm[key+("_online" if on else "_frozen")]=dict(exact=float((P.argmax(1)==Y[ix]).mean()),brier=float(((P.cumsum(1)[:,:3]-E)**2).mean()),scores_used_after_delay=C)
 out[tag]=dict(n=len(ix),train=int(train.sum()),arms=arm)
print(json.dumps(dict(sessions=len(d),results=out),indent=2))
