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
def walk(ix,state,Y,on):
 h=np.ones((9,4));np.add.at(h,(state[train],Y[train]),1)
 P=[];ptr=0
 for n,j in enumerate(ix):
  while on and ptr<n and i[ix[ptr]]+2<=i[j]:
   k=ix[ptr];assert t[k]<o[j]
   h[state[k],Y[k]]+=1;ptr+=1
  v=h[state[j]];P.append(v/v.sum())
 return np.array(P)
out={}
for a,b in (("2019-01-01","2020-01-01"),("2020-01-01","2022-01-01")):
 ix=np.flatnonzero((o>=np.datetime64(a))&(t<np.datetime64(b)))
 groups=np.unique(o[ix].astype("datetime64[M]"),return_inverse=True)[1]
 rng=np.random.default_rng(20261216)
 indices=rng.integers(groups.max()+1,size=(4000,groups.max()+1))
 N=np.bincount(groups)[indices].sum(1)
 DD={};res={}
 for target,name in enumerate(("sp500","gld")):
  yy=Y[target]; truth=yy[ix,None]<=np.arange(3)[None,:]
  for source,sname in enumerate(("sp500","gld")):
   for on in (False,True):
    P=walk(ix,X[source],yy,on);R=walk(ix,3*X[source]+Z[source],yy,on)
    bp=((P.cumsum(1)[:,:3]-truth)**2).mean(1)
    br=((R.cumsum(1)[:,:3]-truth)**2).mean(1)
    q=name+"_from_"+sname+("_online" if on else "_frozen")
    DD[q]=br-bp
    res[q]=dict(ratio_brier=float(bp.mean()),conc_brier=float(br.mean()),ratio_exact=float((P.argmax(1)==yy[ix]).mean()),conc_exact=float((R.argmax(1)==yy[ix]).mean()))
 def difference(on):
  tag="_online" if on else "_frozen";w=DD["sp500_from_sp500"+tag]-DD["gld_from_gld"+tag]
  ci=np.quantile(np.bincount(groups,weights=w)[indices].sum(1)/N,[.025,.975])
  return {"delta":float(w.mean()),"ci":ci.tolist()}
 out[a[:4]]=dict(n=len(ix),blocks=int(groups.max()+1),results=res,difference_online=difference(True),difference_frozen=difference(False))
print(json.dumps(dict(train=int(train.sum()),common_days=len(d),common_date_sha=fingerprint,results=out),indent=2))
