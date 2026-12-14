import sys,hashlib
from pathlib import Path
import numpy as np
import json
FAMILIES=[
 ("peg","joint","joint"),
 ("open","joint","joint"),
 ("dict","dynamic","dynamic"),
]
PINS=["959a2e2ff7772c8d93f0f671b07c62b88055088ccd3dc7232b8544037fdac799","54ea1c2e17c870202d2ee298666739ced527f925aa622e8c8042250671853628","1268476bcfc3c86276c215643d03359cabaeb9062e29827ec028299a2734f763","5eef61bd0d38352415f25a1930653664ef849d07022ecee3ee8813415bf547a8","847d10846db85e498398d408ecf51bcfe728541b9587105d78a7ab1857ae97bb","ef0ae223a64c2b9067f99d2a526e3fb3f60edd66462a64faed14e7ff7b3c465b"]
def load_model(f,s,fam,expected,paths):
 code=Path(f).read_text()
 assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==expected
 if fam=='peg':
  old='prob=p.copy();prob[I[S]]=expit(off[I[S]]+raw[S]*fit.x[0]);Q=prob>prior'
  new=old+'\n if name==select:\n  selected[:]=[O.copy(),y.copy(),cut.copy(),(Q!=cut).copy(),np.isin(np.arange(len(y)),I[S])]'
 else:
  old='prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@fit.x)'
  new=old+'\n if name==select:\n  selected[:]=[O.copy(),y.copy(),b.copy(),((prob>prior)!=b).copy(),np.isin(np.arange(len(y)),I[mo])]'
 assert code.count(old)==1 and code.count('print(json.dumps(out))')==1
 code=code.replace(old,new).replace('print(json.dumps(out))','')
 selected=[];orig=sys.argv
 try:
  sys.argv=[str(f),*paths]
  exec(compile(code,str(f),'exec'),dict(__name__='__main__',select=s,selected=selected))
 finally:sys.argv=orig
 assert len(selected)==5
 return selected
def analyze(v):
 t,y,b=v[0][:3]
 assert all(np.array_equal(a,z) for v1 in v for a,z in zip(v1[:3],[t,y,b]))
 mo=t>=1609459200
 assert np.sum(mo) in [364,8759]
 q=mo&np.logical_and.reduce([k[4] for k in v]);F=np.array([k[3]&q for k in v]);err=b!=y
 cls=[y==i for i in [0,1]];N=np.array([np.sum(mo&h) for h in cls]);w=np.array([50/N[int(i)] for i in y]);base=100-np.sum(w[mo&err])
 allfix=(F.any(0)&err);union=np.sum(w[allfix]);vals=sorted(w[allfix],reverse=True);i=np.searchsorted(np.cumsum(vals),60-base)+1;minimum=int(i) if i<=len(vals) else None
 out=dict(base=base,n=int(mo.sum()),common=int(q.sum()),class_n=N.tolist(),oracle=base+union,minimum=minimum,arms={},repair_signatures={})
 for i0,(f,_,__) in enumerate(FAMILIES):
  a=F[i0];fx=a&err;ha=a&~err
  out['arms'][f]=dict(switches=int(a.sum()),fix=int(fx.sum()),harm=int(ha.sum()),ba=float(base+np.sum(w[fx])-np.sum(w[ha])))
 signs=np.array([1,2,4])@F;counts=np.bincount(signs[mo&err],minlength=8)
 out['repair_signatures']=counts.tolist()
 months=t.astype('datetime64[s]').astype('datetime64[M]')
 groups=[np.flatnonzero(q&(months==m)&(b==j)) for m in np.unique(months[q]) for j in [0,1]]
 rng=np.random.default_rng(42);placebos=[]
 for l in range(256):
  u=np.zeros(len(t),bool)
  for q0 in groups:
   u[q0]=np.any([rng.permutation(f[q0]) for f in F],axis=0)
  placebos.append(base+np.sum(w[err&u]))
 out['witness']=np.quantile(placebos,[.05,.5,.95]).tolist()
 out['union_activation']=int(F.any(0).sum())
 out['union_errors']=int(allfix.sum())
 out['joint_nulls']={}
 calendar=(t//21600)%4 if int(mo.sum())==8759 else (t//86400+3)%7
 for strat in [False,True]:
  G=([[np.flatnonzero(q&(months==m)&(b==j)&(calendar==k)) for k in np.unique(calendar[q])] for m in np.unique(months[q]) for j in [0,1]] if strat else [[g] for g in groups])
  G=[l for k0 in G for l in k0 if len(l)]
  rng=np.random.default_rng(42+31*strat)
  a=[]
  for iteration in range(256):
   Tf=np.zeros_like(F)
   for g in G: Tf[:,g]=F[:,rng.permutation(g)]
   Tu=Tf.any(0)
   assert np.array_equal(np.bincount(np.array([1,2,4])@Tf,minlength=8),np.bincount(signs,minlength=8))
   assert int(Tu.sum())==out['union_activation']
   a.append([base+np.sum(w[err&Tu]),int((err&Tu).sum())])
  out['joint_nulls']['calendar' if strat else 'month']=np.quantile(np.array(a),[.05,.5,.95],axis=0).T.tolist()
 return out
assert len(sys.argv)==14
src=sys.argv[1:7];annual=sys.argv[7:9];bz,ez1,ez2,pz,july=sys.argv[9:14]
H=[]
for day in [0,1]:
 v=[]
 for i,(fam,Hsel,Dsel) in enumerate(FAMILIES):
  paths=[annual[day],bz,ez1,ez2,pz,july] if fam=='peg' else [bz,ez1,ez2,july,annual[day]]
  v.append(load_model(src[3*day+i],[Hsel,Dsel][day],fam,PINS[3*day+i],paths))
 H.append(analyze(v))
print(json.dumps(dict(H1=H[0],D1=H[1])))

