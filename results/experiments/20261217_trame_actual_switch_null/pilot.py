"""Actual-switch matched retrospective null for frozen prequential variants."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
root=Path(sys.argv[1])
def ts(s):return int(np.datetime64(s,'s').astype(int))
F={'H1':('exotic115','cut','min15',3600,'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'),
   'D1':('daily39','additive','daily',86400,'d5428f7fae26f6d0bdad6c50e00ec3a988f07be5745c41bcf2952e156e6f15c4')}
def ba(p,q):return float((p[q].mean()+(~p[~q]).mean())/2)
def run(kind,b):
 path=root/b[0]/'private_predictions.npz'
 zz=np.load(path)
 if hashlib.sha256(path.read_bytes()).hexdigest()!=b[4]:
  assert kind=='D1'
  logical=hashlib.sha256()
  for k in zz.files:
   logical.update(k.encode());logical.update(zz[k].tobytes())
  assert logical.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 t,y=zz['t'],zz['y'].astype(bool); horizon=b[3]
 assert (np.diff(t)>=horizon).all() and t.max()<ts('2022-01-01')
 a,bv=zz[b[1]]-zz['prior'],zz[b[2]]-zz['prior']
 A,B=a>0,bv>0; D=A!=B; advantage=(B==y)
 tr=t<ts('2020-01-01'); te=~tr
 gap=abs(abs(a)-abs(bv));cut=np.median(gap[tr&D])
 group=2*A.astype(int)+(gap>cut)
 bank={}; capacity={}
 for k in ('frozen','online','decayed'):
  counts=np.zeros((4,2));p=A.copy();j=0; seen=[];last=int(t[0])-horizon
  for i,t0 in enumerate(t):
   o=int(t0)-horizon
   if k=='decayed':counts*=2.0**(-(o-last)/(30*86400))
   while j<i and t[j]<=o:
    if D[j] and (k!='frozen' or tr[j]):
     w=2.0**(-(o-int(t[j]))/(30*86400)) if k=='decayed' else 1.0
     counts[group[j],int(advantage[j])]+=w
    j+=1
   assert not (j<i and t[j]<=o)
   if te[i] and D[i]:
    n=counts[group[i]].sum();seen.append(float(n))
    if n>=12 and (counts[group[i],1]+2)/(n+4)>.55:p[i]=B[i]
   last=o
  bank[k]=p[te];capacity[k]=dict(maximum=max(seen),eligible_at_least_12=sum(x>=12 for x in seen))
 ref=A[te];target=y[te];mon=t[te];years=[mon<ts('2021-01-01'),mon>=ts('2021-01-01')]

 k='decayed' if kind=='H1' else 'online'; fit=bank[k]
 switches=fit!=ref
 assert int(switches.sum())==({'H1':109,'D1':24}[kind])
 known=(D[te]); assert np.all(~switches|known)
 month=mon.astype('datetime64[s]').astype('datetime64[M]')
 up=.5/target.sum();down=.5/(~target).sum()
 rng=np.random.default_rng(20261217);g=np.zeros(10000); strata=[]
 for m in np.unique(month):
  for sign in (False,True):
   ok=(month==m)&(ref==sign)&known
   n=int(ok.sum());k0=int((ok&switches).sum())
   if k0==0:continue
   nerr=int(np.sum(target[ok]!=sign))
   hit=rng.hypergeometric(nerr,n-nerr,k0,size=g.shape)
   g+=(down if sign else up)*hit-(up if sign else down)*(k0-hit)
   strata.append([str(m),bool(sign),n,k0])
 gain=ba(fit,target)-ba(ref,target)
 return dict(variant=k,n=int(te.sum()),observed_switches=int(switches.sum()),observed_gain=gain,
  conditional_null_ci_med=np.quantile(g,[.025,.5,.975]).tolist(),conditional_null_mean=float(g.mean()),
  empirical_percentile=float(((g<gain-1e-12).sum()+.5*(np.abs(g-gain)<=1e-12).sum())/len(g)),strata=strata)
print(json.dumps({h:run(h,b) for h,b in F.items()},indent=2))
