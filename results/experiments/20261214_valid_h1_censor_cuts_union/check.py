import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==2
hs=['ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['cut']>p
W=[]
for a,k,bk,n in zip(maps[1:],('min5',),('cut',),(10482,)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert n is None or v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==1
e=b!=y
orig=t-3600; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')
A=np.array([(maps[1][k]>p)!=b for k in ('min1','min5','min15')])
assert sum(A[1])==10482 and np.unique(A,axis=0).shape[0]==3
ut=A.any(0); maj=A.sum(0)>=2
res={}
for lbl,w in [('total',np.ones(len(t),bool))]+[(str(k),Y==k) for k in np.unique(Y)]:
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w
 er=wt*e; gg=np.where(e,wt,-wt);base=wt[~e].sum()
 r=lambda u:float(er[u].sum())
 R={'base':base,'individual_oracles':[base+r(row) for row in A],'union_oracle':base+r(ut),'masks_n':[int(sum(row&w)) for row in A],
 'unique_repairs':[int(sum(w&e&row&(A.sum(0)==1))) for row in A],'added_repair_count_outside_min5':int(sum(w&e&ut&~A[1])),
 'jaccard':{f'{i}-{j}':float(sum(w&A[i]&A[j])/sum(w&(A[i]|A[j]))) for i,j in combinations(range(3),2)},
 'actual_maj':base+gg[maj].sum(),'actual_min5':base+gg[A[1]].sum()}
 g=np.random.default_rng(42);n=np.full(4096,base);delta=np.zeros(4096)
 for mo in np.unique(M[w]):
  for d in (0,1):
   ix=np.flatnonzero(w&(M==mo)&(b==d))
   if not len(ix):continue
   v=er[ix];c=ut[ix];ex=(ut&~A[1])[ix]
   V=np.array([(v@np.roll(c,j),v@np.roll(ex,j)) for j in range(len(ix))])
   pick=V[g.integers(len(V),size=len(n))];n+=pick[:,0];delta+=pick[:,1]
 R|={'null':float(np.median(n)),'ge':float(np.mean(n>=R['union_oracle']-1e-10)),'increment':r(ut&~A[1]),'increment_null':float(np.median(delta)),'increment_ge':float(np.mean(delta>=r(ut&~A[1])-1e-10))}
 res[lbl]=R
print(json.dumps(res))
