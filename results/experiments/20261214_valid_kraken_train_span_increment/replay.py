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

KR_PINS=["f2a08a03525d4b34c66cbd3a9a49b7c9ce0164947a15df80d1216a61ec9b4c2f","2f53df52ac894e292dbce923537e9782a4fbfdff659c1570bb1fa083e1fd2f70"]
def kraken(path,day,argv):
 p=Path(path);assert hashlib.sha256(p.read_bytes()).hexdigest()==KR_PINS[day]
 s=p.read_text();line='prob=p.copy();prob[I[mo]]=expit(off[I[mo]]+Z[mo]@f.x)'
 assert s.count(line)==1 and s.count('print(json.dumps(out))')==1
 s=s.replace(line,line+"\n  if name=='sync': selected.append([O.copy(),y.copy(),b.copy(),((prob>prior)!=b).copy(),np.isin(np.arange(len(y)),I[mo])])").replace('print(json.dumps(out))','')
 selected=[];orig=sys.argv
 try:
  sys.argv=[str(path),*argv]
  exec(compile(s,str(p),'exec'),dict(__name__='__main__',selected=selected))
 finally:sys.argv=orig
 assert len(selected)==2
 return selected
def analyze(v,adds):
 t,y,b=v[0][:3]
 assert all(np.array_equal(a,z) for v1 in [*v,*adds] for a,z in zip(v1[:3],[t,y,b]))
 mo=t>=1609459200
 q=mo&np.logical_and.reduce([k[4] for k in [*v,*adds]])
 w0=[50/np.sum(mo&(y==j)) for j in [0,1]];w=np.where(y,w0[1],w0[0]);err=b!=y
 old=np.logical_or.reduce([k[3] for k in v])&q
 new=[u[3]&q for u in adds];A=old&err; potential=q&err&~A
 base=100-w[mo&err].sum()
 D=t.astype('datetime64[s]').astype('datetime64[M]')
 groups=[np.flatnonzero(q&(D==m)&(b==j)) for m in np.unique(D[q]) for j in [False,True]]
 out=dict(n=int(mo.sum()),common=int(q.sum()),old_repairs=int(A.sum()),old_ceiling=float(base+w[A].sum()),arms={})
 for i,(l,k) in enumerate(zip(['short2019','long2017_19'],new)):
  uniq=potential&k
  rng=np.random.default_rng(42);trial=[]
  for j0 in range(256):
   draw=np.zeros(len(t),bool)
   for g in groups:draw[g]=rng.permutation(k[g])
   trial.append(int(np.sum(draw&potential)))
  out['arms'][l]=dict(switches=int(k.sum()),repairs=int((err&k).sum()),unique=int(uniq.sum()),exclusive_after_other=int((uniq&~new[1-i]).sum()),ceiling=float(base+w[A|uniq].sum()),placebo=np.quantile(trial,[.05,.5,.95]).tolist())
 out['two_added']=int(np.sum((new[0]|new[1])&potential));out['added_in_both']=int(np.sum(new[0]&new[1]&potential))
 return out
assert len(sys.argv)==19
src=sys.argv[1:7];vs=sys.argv[7:9];annual=sys.argv[9:11];bz,ez1,ez2,pz,july,eth,btc,root=sys.argv[11:19]
H=[]
for day in [0,1]:
 v=[]
 for i,(fam,Hsel,Dsel) in enumerate(FAMILIES):
  paths=[annual[day],bz,ez1,ez2,pz,july] if fam=='peg' else [bz,ez1,ez2,july,annual[day]]
  v.append(load_model(src[3*day+i],[Hsel,Dsel][day],fam,PINS[3*day+i],paths))
 paths=[eth,root,annual[0]] if day==0 else [btc,eth,annual[1]]
 H.append(analyze(v,kraken(vs[day],day,paths)))
print(json.dumps(dict(H1=H[0],D1=H[1])))

