from pathlib import Path
import numpy as np
import sys,json
def capture(code,raw):
 s=Path(code).read_text().split("\nm=np.array")[0]
 s=s.replace('strftime("%Y-%m")','strftime("%Y-%m-%d")')
 ns={"__name__":"capture"}; old=sys.argv
 try:
  sys.argv=[code,raw]
  exec(compile(s,code,"exec"),ns)
 finally: sys.argv=old
 return {r[0]:(r[1],r[2],r[5]) for r in ns["rows"]}
n,s=capture(*sys.argv[1:3]),capture(*sys.argv[3:5])
d=sorted(set(n)&set(s));month=np.array([k[:7] for k in d])
blocks=np.unique(month); v1=np.array([n[k] for k in d]);v2=np.array([s[k] for k in d])
def aggregate(y,a):
 return np.array([[(a[(m==month)&y]).sum(),((~a)[(m==month)&(~y)]).sum(),
 ((m==month)&y).sum(),((m==month)&(~y)).sum()] for m in blocks])
def make(v):
 y,g,p=v.T
 return [aggregate(y,g),aggregate(y,p)]
ac=[make(v1),make(v2)]
def bacc(v):return .5*(v[...,0]/v[...,2]+v[...,1]/v[...,3])
def delta(p,idx):
 g,b=ac[p];return bacc(g[idx].sum(1))-bacc(b[idx].sum(1))
rng=np.random.default_rng(20261211)
i=rng.integers(len(blocks),size=(2000,len(blocks)));j=rng.integers(len(blocks),size=i.shape)
common=(delta(0,i)+delta(1,i))/2
split=(delta(0,i)+delta(1,j))/2
def ci(x):return np.quantile(x,[.025,.975]).tolist()
def net(v):y,g,p=v.T;return (g==y).astype(int)-(p==y).astype(int)
obs=[float(bacc(g.sum(0))-bacc(p.sum(0))) for g,p in ac]
print(json.dumps(dict(n_common=len(d),nvda_raw_n=len(n),spx_raw_n=len(s),months=len(blocks),delta_nvda=obs[0],delta_spx=obs[1],
 delta_avg=float(np.mean(obs)),interval_common=ci(common),interval_independent=ci(split),
 corr_net=float(np.corrcoef(net(v1),net(v2))[0,1]),corr_true_direction=float(np.corrcoef(v1[:,0],v2[:,0])[0,1])),indent=2))
