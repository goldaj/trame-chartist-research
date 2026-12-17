"""Oracle-only exact allocation and frozen small-roster coverage."""
import hashlib,itertools,json,sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
def at(s):return int(np.datetime64(s,'s').astype(int))
Y17,Y20,Y21,Y22=map(at,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
def test(sub,key):
 p=root/sub/'private_predictions.npz';z=np.load(p)
 if key=='cut':
  assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
 else:
  h=hashlib.sha256()
  for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
  assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 t=z['t'];y=z['y'].astype(bool);assert t.min()>=Y17 and t.max()<Y22 and (np.diff(t)>0).all()
 tr=t<Y20; te=~tr; b=z[key]>z['prior']; r=b!=y
 seen={b[tr].tobytes():key}; cols=[];drop={}
 for k in sorted(set(z.files)-{'t','y','prior',key}):
  p=z[k]>z['prior']; v=p[tr].tobytes()
  if v in seen:drop[k]=seen[v];continue
  seen[v]=k;cols.append((k,p))
 names=[k for k,_ in cols]
 R=np.array([(p==y)&r for _,p in cols],dtype=bool)
 W=R.sum(axis=0)
 def describe(mask,g):
  n1=int((g&y).sum());n0=int((g&~y).sum());assert min(n0,n1)>0
  bacc=50*((g&y&~r).sum()/n1+(g&~y&~r).sum()/n0)
  lift=50*((mask&g&y).sum()/n1+(mask&g&~y).sum()/n0)
  return dict(n=int(g.sum()),baseline=float(bacc),cap=float(bacc+lift),lift=float(lift),repairs=int((mask&g).sum()),
              unrepaired=int((g&r&~mask).sum()),errors=int((g&r).sum()))
 groups=[te, (t>=Y20)&(t<Y21), t>=Y21]
 fit=[]
 n1=int((tr&y).sum());n0=int((tr&~y).sum())
 for k in (1,2,3):
  best=None; bestval=-1
  for i in itertools.combinations(range(len(names)),k):
   u=R[list(i)].any(axis=0)&tr
   val=int((u&y).sum())*n0+int((u&~y).sum())*n1
   if val>bestval:bestval=val;best=i
  u=R[list(best)].any(axis=0);fit.append(dict(budget=k,names=[names[i] for i in best],train=describe(u,tr),monitor=[describe(u,g) for g in groups]))
 weight=np.where(y,50/(te&y).sum(),50/(te&~y).sum())*te
 shares=weight/np.maximum(W,1)
 table={name:dict(shapley_pp=float(shares[m].sum()),exclusive=int((m&te&(W==1)).sum()),coverage=int((m&te).sum())) for (name,_),m in zip(cols,R)}
 full=[describe(W>0,g) for g in groups]
 assert abs(sum(s['shapley_pp'] for s in table.values())-full[0]['lift'])<1e-8
 assert np.array_equal(z['constant'],z['prior'])
 structural=R[[i for i,k in enumerate(names) if k!='constant']].any(axis=0)
 return dict(train_clones=drop,full=full,without_prior_tie_control=[describe(structural,g) for g in groups],selected=fit,coverage=table)
print(json.dumps(dict(H1=test('exotic115','cut'),J1=test('daily39','additive')),indent=2))
