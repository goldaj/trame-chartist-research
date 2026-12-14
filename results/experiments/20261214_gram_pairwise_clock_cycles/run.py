import numpy as np
import json
PAIR=((0,1),(1,2),(2,0))
def frames(x,m,t):
 last=[np.flatnonzero(m[i,:t+1])[-1] for i in range(3)]
 v=[x[i,j] for i,j in enumerate(last)]
 age=t-np.array(last)
 true=[];pair=[];latest=[];rob=[]
 for a,b in PAIR:
  k=np.flatnonzero(m[a,:t+1]&m[b,:t+1])[-1]
  pair.append(np.sign(x[a,k]-x[b,k]))
  latest.append(np.sign(v[a]-v[b]))
  true.append(np.sign(x[a,t]-x[b,t]))
  gap=v[a]-v[b]
  rob.append(np.sign(gap) if abs(gap)>age[a]+age[b] else 0)
 return np.array([true,pair,latest,rob])
def run():
 x=np.array([[1,1,0],[0,1,1],[0,0,1]]);m=np.array([[1,0,1],[1,1,0],[1,1,1]],dtype=bool)
 F=frames(x,m,2)
 fixture=F.tolist()
 assert F[1].tolist()==[1,1,1] and F[0].tolist()!=[1,1,1]
 rng=np.random.default_rng(20261214)
 acc=[]
 for _ in range(4096):
  x=np.cumsum(rng.integers(-1,2,size=(3,33)),axis=1)
  m=rng.random((3,33))<.65;m[:,0]=True
  F=frames(x,m,31)
  x[:,32]*=-1;m[:,32]=~m[:,32]
  assert np.array_equal(F,frames(x,m,31))
  a=F[1:]
  edges=(a!=0)
  wrong=edges & (a!=F[0])
  loop=(a==1).all(axis=1)|(a==-1).all(axis=1)
  assert not wrong[2].any() and not loop[2]
  acc.append(np.stack((edges.sum(axis=1),wrong.sum(axis=1),loop,(~edges).any(axis=1)),axis=1))
 return dict(fixture=fixture,views=['pairwise_last_common','latest_per_asset','interval_certificate'],columns=['edges_total','wrong_edges','cycle_cases','incomparable_cases'],counts=np.array(acc).sum(axis=0).tolist(),cases=len(acc))
if __name__=="__main__":
 print(json.dumps(run(),indent=2))
