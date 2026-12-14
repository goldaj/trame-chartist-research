import sys,json
from pathlib import Path
import numpy as np
paths=sys.argv[1:3]
inputs=sys.argv[3:]
def run(path, marker):
 src=Path(path).read_text().replace('out={}','out={}; Q={}')
 assert src.count(marker)==1
 src=src.replace(marker," Q[name]=q.copy()\n"+marker).replace('print(json.dumps(out))','')
 sys.argv=[path,*inputs]
 g={};exec(compile(src,path,'exec'),g);return g
T=run(paths[0]," out[name]={'train':int(sum(tr))}")
A=run(paths[1]," out[name]={'train':int(sum(tr))}")
for n in ('o','t','y','p','s','B'):assert np.array_equal(T[n],A[n])
o,t,y,p,s,b,M=(T[n] for n in ('o','t','y','p','s','B','M'))
I=np.intersect1d(T['I'],A['I'])
def f(q):return q!=b
U=np.array([f(T['Q']['long'][k]) for k in ('native','synthetic','lag')]).any(0)
V=np.array([f(A['Q']['long'][k]) for k in ('split','atomic')]).any(0)
F=f(A['Q']['long']['clock_control'])
mar=abs(p-s)
rng=np.random.default_rng(42)
out={}
for name,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 D=(o>=lo)&(o<hi)&np.isin(np.arange(len(o)),I)
 E=D&(y!=b);N=E&~U
 weights=np.where(y,.5/sum(D&y),.5/sum(D&~y))
 est=lambda mask:100*sum(weights*(D&(~E|mask)))
 bins=np.searchsorted(np.quantile(mar[(o>=1483228800)&(t<1577836800)&np.isin(np.arange(len(o)),I)],[.2,.4,.6,.8]),mar,side='right')
 sim=np.zeros(2048,dtype=int)
 for mon in np.unique(M[D]):
  for cl in (0,1):
   for j in range(5):
    q=D&(M==mon)&(b==cl)&(bins==j)
    n=int(sum(q&N)); m=int(sum(q&~N)); k=int(sum(q&V))
    if k:sim+=rng.hypergeometric(n,m,k,2048)
 out[name]=dict(n=int(D.sum()),base=est(np.zeros(len(o),bool)),old=est(U),activity=est(U|V),plus_fixed=est(U|V|F),activity_new=int(sum(N&V)),fixed_new=int(sum(N&~V&F)),activity_harms=int(sum(D&V&~E)),null=np.quantile(sim,[.05,.5,.95]).tolist())
print(json.dumps(out))
