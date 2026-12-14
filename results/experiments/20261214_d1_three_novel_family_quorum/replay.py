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

assert len(sys.argv)==10
fs=sys.argv[1:4];hour=sys.argv[4];bz,e1,e2,gold,july=sys.argv[5:10]
v=[]
for i,(fam,_,Dsel) in enumerate(FAMILIES):
 paths=[hour,bz,e1,e2,gold,july] if fam=='peg' else [bz,e1,e2,july,hour]
 v.append(load_model(fs[i],Dsel,fam,PINS[i+3],paths))
t,y,b=v[0][:3]
assert all(np.array_equal(a,z) for v1 in v for a,z in zip(v1[:3],[t,y,b]))
mo=t>=1609459200
assert mo.sum()==364
q=mo&np.logical_and.reduce([k[4] for k in v]);F=np.array([k[3]&q for k in v])
err=b!=y
cls=[y==i for i in [0,1]];N=np.array([np.sum(mo&h) for h in cls])
w=np.array([50/N[int(i)] for i in y]);base=100-np.sum(w[mo&err]);votes=F.sum(0)
months=t.astype('datetime64[s]').astype('datetime64[M]')
clock=(t//86400+3)%7
mon=np.unique(months[mo])
groups=[np.flatnonzero(q&(months==m)&(b==j)&(clock==k)) for m in mon for j in [0,1] for k in range(7)]
out=dict(base=base,n=int(mo.sum()),common=int(q.sum()),class_n=N.tolist(),rules={})
for name,f in [('at_least_1',votes>=1),('exactly_1',votes==1),('at_least_2',votes>=2),('all_3',votes==3)]:
 switched=f&mo
 fix=switched&err;bad=switched&~err
 sig=w*np.where(err,1.,-1.)
 agg=np.array([[np.sum(m&(y==c)&fix)-np.sum(m&(y==c)&bad) for c in [0,1]]+[np.sum(m&(y==c)) for c in [0,1]] for k in mon for m in [mo&(months==k)]])
 a=agg[np.random.default_rng(42).integers(0,len(mon),(4096,len(mon)))].sum(1)
 lows=float(np.quantile(50*(a[:,:2]/a[:,2:]).sum(1),.05))
 rng=np.random.default_rng(42)
 vals=[]
 for i in range(256):
  P=np.zeros(len(t),bool)
  for g in groups:P[g]=rng.permutation(switched[g])
  assert P.sum()==switched.sum()
  vals.append(base+sig[P].sum())
 out['rules'][name]=dict(switches=int(switched.sum()),fix=int(fix.sum()),harm=int(bad.sum()),score=float(base+sig[switched].sum()),paired_q05=lows,placebo=np.quantile(vals,[.05,.5,.95]).tolist())
print(json.dumps(out))

