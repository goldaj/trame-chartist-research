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
for i,(fam,Hsel,_) in enumerate(FAMILIES):
 paths=[hour,bz,e1,e2,gold,july] if fam=='peg' else [bz,e1,e2,july,hour]
 v.append(load_model(fs[i],Hsel,fam,PINS[i],paths))
t,y,b=v[0][:3]
assert all(np.array_equal(a,z) for v1 in v for a,z in zip(v1[:3],[t,y,b]))
mo=t>=1609459200
assert mo.sum()==8759
q=mo&np.logical_and.reduce([k[4] for k in v]);F=np.array([k[3]&q for k in v])
err=b!=y
cls=[y==i for i in [0,1]];N=np.array([np.sum(mo&h) for h in cls])
w=np.array([50/N[int(i)] for i in y]);base=100-np.sum(w[mo&err]);votes=F.sum(0)
months=t.astype('datetime64[s]').astype('datetime64[M]')
clock=(t//21600)%4
mon=np.unique(months[mo])

sw=(votes==3)&mo
fx=sw&err;ha=sw&~err
def calc(m):
 N=np.array([np.sum(m&g) for g in cls]);assert (N>0).all()
 def count(s):return np.array([int(np.sum(m&s&g)) for g in cls])
 repair=count(fx);harm=count(ha); B=count(~err)
 return dict(n=int(m.sum()),switches=int(np.sum(m&sw)),fix=repair.tolist(),harm=harm.tolist(),base=float(50*np.sum(B/N)),gain=float(50*np.sum((repair-harm)/N)),global_contribution=float(np.sum(w[m&fx])-np.sum(w[m&ha])))
mon=np.unique(months[mo])
by_month={str(k):calc(mo&(months==k)) for k in mon}
trim=[calc(mo&np.isin(months,mon[i:i+3])) for i in [0,3,6,9]]
loo=[calc(mo&(months!=k))['gain'] for k in mon]
print(json.dumps(dict(overall=calc(mo),month=by_month,quarter=trim,leave_month_min_med_max=np.quantile(loo,[0,.5,1.]).tolist())))
