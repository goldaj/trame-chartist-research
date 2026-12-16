import csv,sys,json
from pathlib import Path
from hashlib import sha256
import numpy as np
start=np.datetime64("2017-01-01");end=np.datetime64("2022-01-01")
def read(path,dkey,pkey,pin):
 raw=Path(path).read_bytes();assert sha256(raw).hexdigest()==pin
 z={}
 for r in csv.DictReader(raw.decode().splitlines()):
  d=np.datetime64(r[dkey])
  assert d<end and d.astype(object).weekday()<5
  if d<start or r[pkey] in ("","."):continue
  assert d not in z
  z[d]=float(r[pkey])
 return z
f=read(sys.argv[1],"observation_date","SP500","6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450")
g=read(sys.argv[2],"session","close","5698867fe351d57961b8aca3fd6ec5bb00ee55c0feb6e7faa79b92d96051653e")
d=np.array(sorted(set(f)&set(g)))
assert all(np.isfinite(v) and v>0 for src in (f,g) for v in src.values())
native=[{day:k for k,day in enumerate(sorted(z))} for z in (f,g)]
dates=np.array([[z[x] for x in d] for z in native])
fingerprint=sha256(d.astype("<i8").tobytes()).hexdigest()
close=np.array([[z[x] for x in d] for z in (f,g)])
r=np.abs(np.diff(np.log(close),axis=1)); i=np.arange(49,len(d)-1)
for z in dates:
 good=np.diff(z)==1
 i=i[good[i[:,None]-np.arange(49,-1,-1)].all(1)]
m=np.diff(d).astype(int);i=i[(m[i[:,None]-np.arange(49,-1,-1)]<=5).all(1)]
t=d[i+1];o=d[i]
v=r[:,i[:,None]-np.arange(49,1,-1)[None,:]]
assert v.shape[-1]==48 and (d[i-1]<o).all()
med=np.median(v[:,:,-24:],axis=2);old=np.median(v[:,:,:24],axis=2)
assert (med>0).all() and (old>0).all()
Yraw=r[:,i]/med
train=t<np.datetime64("2019-01-01")
Y=np.array([np.digitize(y0,np.quantile(y0[train],[.25,.5,.75])) for y0 in Yraw])
X=np.digitize(med/old,[.8,1.25])
L=v[:,:,-24:];hh=(L**2).sum(2)/L.sum(2)**2
Z=np.array([np.digitize(z,np.quantile(z[train],[1/3,2/3])) for z in hh])
L0=r[:,i[:,None]-np.arange(26,2,-1)[None,:]]
h0=(L0**2).sum(2)/L0.sum(2)**2
D=np.array([np.digitize(a,np.quantile(b[train],[1/3,2/3])) for a,b in zip(h0,hh)])
datehash=o.astype(np.int64).astype(np.uint64)
datehash=(datehash^(datehash>>16))*np.uint64(0x7feb352d)
rot=((datehash^(datehash>>15))%3).astype(int)
def walk(ix,state,Y,on,nn):
 h=np.ones((nn,4));np.add.at(h,(state[train],Y[train]),1)
 P=[];N=[];ptr=0
 for n,j in enumerate(ix):
  while on and ptr<n and i[ix[ptr]]+2<=i[j]:
   k=ix[ptr];assert t[k]<o[j]
   h[state[k],Y[k]]+=1;ptr+=1
  v=h[state[j]];P.append(v/v.sum());N.append(v.sum()-4)
 return np.array(P),np.array(N)
out={}
for a,b in (("2019-01-01","2020-01-01"),("2020-01-01","2022-01-01")):
 ix=np.flatnonzero((o>=np.datetime64(a))&(t<np.datetime64(b))); res={}
 for target,name in enumerate(("sp500","gld")):
  yy=Y[target]; truth=yy[ix,None]<=np.arange(3)[None,:]
  native=3*X[target]+Z[target];partner=Z[1-target]
  controls={"partner":partner,"lag":D[1-target],"rotate":(partner+rot)%3}
  for on in (False,True):
   P,_=walk(ix,native,yy,on,9)
   params={"native":(P,None)}
   for key,q in controls.items():
    state=3*native+q
    V,N=walk(ix,state,yy,on,27);w=(N/(N+24))[:,None]
    counts=np.bincount(state[train],minlength=27)
    metrics=dict(train_min=int(counts.min()),train_sparse_less24=int((counts<24).sum()),weight=float(w.mean()))
    params[key]=(V,metrics);params[key+"_gentle"]=(w*V+(1-w)*P,metrics)
   for key,(A,m) in params.items():
    label=key+("_online" if on else "_frozen")
    res.setdefault(name,{})[label]=dict(brier=float(((A.cumsum(1)[:,:3]-truth)**2).mean()),exact=float((A.argmax(1)==yy[ix]).mean()),metrics=m)
 out[a[:4]]=dict(n=len(ix),results=res)
print(json.dumps(dict(train=int(train.sum()),common_days=len(d),common_date_sha=fingerprint,results=out),indent=2))
