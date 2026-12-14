import sys,json,hashlib
from pathlib import Path
import numpy as np
W,R,H,T,K,P=sys.argv[1:]
def run(file,h,argv,is_phase):
 data=Path(file).read_bytes();assert hashlib.sha256(data).hexdigest()==h
 x=data.decode()
 if is_phase:
  needle=" out[name]={'train':int(sum(w))}"
  x=x.replace(needle," stash[name]=(probs['phase']>s).copy()\n"+needle)
 else:
  needle=" out[name]={'train':int(sum(tr))}"
  x=x.replace(needle," stash[name]=q.copy()\n"+needle)
 assert x.count('stash[name]')==1
 sys.argv=[file,*argv];ctx={'stash':{},'print':lambda *_:None}
 exec(compile(x,file,'exec'),ctx)
 return ctx
a=run(W,'d775f8ecc1913cf5752a804170968544afcf6c003a6c9660ba7fe97dc0bb2d10',[K,P],False)
b=run(R,'4c011bc4ef7568081df0dffc9b42db6b01996596a892e0fa7edaf9399c0596fc',[K,P],False)
c=run(H,'87b34e4b086cbcad4db2d47e2435b0bdc7ab529a6f26d27d84f53ef5f55229e6',[P],True)
o,y,B=a['o'],a['y'],a['B']
for g in (b,c):
 for name in ('o','y','B'):assert np.array_equal(a[name],g[name])
assert np.array_equal(a['I'],b['I'])
known=np.zeros(len(y),bool);known[a['I']]=True
X=np.stack([a['stash']['long']['count']!=B,b['stash']['long']['runs']!=B,c['stash']['long']!=B])
tree=run(T,'4a8de839288a90921f01a1aed6dd2e08dbad133a3a967c76cab43346d8c6d8f1',[K,P],False)
for v in ('o','y','B'):assert np.array_equal(a[v],tree[v])
A=tree['stash']['long']['position']!=B
X=np.vstack((X,A))
t=a['t']; assert np.array_equal(t,o+3600)
M=a['M']; result={}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 use=(o>=lo)&(o<hi)
 e=y!=B
 w=np.where(y,50/sum(use&y),50/sum(use&~y))
 base=float(w[use&~e].sum())
 def policy(delay):
  cs=lambda u:np.hstack((np.zeros((4,1),int),np.cumsum(u,axis=1)))
  g=cs(X*np.where(e,1,-1));n=cs(X)
  ch=np.full(len(y),-1)
  for i in np.flatnonzero(use):
   h=o[i]-delay*86400
   l=np.searchsorted(t,max(h-30*86400,lo+3600),'left')
   r=np.searchsorted(t,h,'left')
   if r<=l:continue
   assert t[r-1]<o[i]
   s=(g[:,r]-g[:,l])/(n[:,r]-n[:,l]+10)
   s[~X[:,i]]=-np.inf;j=int(s.argmax())
   if s[j]>0: ch[i]=j
  q=ch>=0
  z=np.array([[sum(j&q&e&(y==k))-sum(j&q&~e&(y==k)) for k in (0,1)]+[sum(j&(y==k)) for k in (0,1)] for u in np.unique(M[use]) for j in [use&(M==u)]])
  r=z[np.random.default_rng(41).integers(0,len(z),(4096,len(z)))].sum(1)
  return dict(ba=base+float(w[q&e].sum()-w[q&~e].sum()),repairs=int(sum(q&e)),harms=int(sum(q&~e)),choices=[int(sum(ch==k)) for k in range(4)],per_month=[int(sum(q&(M==u))) for u in np.unique(M[use])],q05=float(np.quantile(50*(r[:,:2]/r[:,2:]).sum(1),.05)))
 result[yr]=dict(n=int(sum(use)), base=base,oracle=base+float(w[use&e&X.any(0)].sum()),fresh=policy(0),stale=policy(30))
print(json.dumps(result))
