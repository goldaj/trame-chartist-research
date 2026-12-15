from pathlib import Path
from hashlib import sha1,sha256
import sys,json,numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def read(i,sha):
 x=Path(sys.argv[i]).read_bytes();assert sha1(f'blob {len(x)}\0'.encode()+x).hexdigest()==sha
 return x
def test(B,E,c,a,s0):
 t,h,y,q,p,I,ok,T,F,amp,valid=B['load_all']('H1',c,a)
 ix,seen=B['exact'](t,t-h)
 V=seen&valid[ix]&valid&ok
 T=T&(t>=s(s0-1))&(t<B['START']-h)
 target=2*y.astype(int)+(amp>np.median(amp[T&valid])).astype(int)
 T=T&V;n0=int(sum(I&valid));I=I&V
 keys=I.nonzero()[0];n=len(keys)
 j,seen=B['exact'](c,t[keys,None]-h*np.arange(50,1,-1))
 assert seen.all() and np.all(c[j]<t[keys,None]-h)
 vol=a[j,4]; L=vol[:,-24:].sum(1); R=vol[:,1:25].sum(1)
 nominal=np.log1p(L)-np.log1p(R)
 q0=np.clip(q[keys],1e-8,1-1e-8);subs=np.c_[1-q0,q0][:,:,None]
 result={}
 for g in ('motion','recurrence'):
  raw=F[g];U=raw[T];m=U.mean(0); sd=np.maximum(U.std(0),1e-8)
  X=np.c_[np.ones(len(t)),np.clip((raw-m)/sd,-4,4),np.eye(4)[target[ix]]]
  np.testing.assert_allclose(raw[keys,2],nominal)
  W=E['initial'](X[T],target[T]);X=X[keys]
  def infer(z):
   pp=E['probabilities'](z@W).reshape(-1,2,2)
   return (pp/pp.sum(2,keepdims=True)*subs).reshape(-1,4)
  Y=infer(X);c0=Y.argmax(1);ii=np.arange(n)
  item={}
  for eps in (1e-8,1e-4):
   d=24*eps
   low=np.log1p(np.maximum(0,L-d))-np.log1p(R+d)
   high=np.log1p(L+d)-np.log1p(np.maximum(0,R-d))
   assert np.all(low<=nominal) and np.all(high>=nominal)
   x=X.copy();z=X.copy()
   x[:,3]=np.clip((low-m[2])/sd[2],-4,4)
   z[:,3]=np.clip((high-m[2])/sd[2],-4,4)
   A,B0=infer(x),infer(z)
   lo=np.minimum(A,B0);up=np.maximum(A,B0)
   assert np.all(Y>=lo-1e-12) and np.all(Y<=up+1e-12)
   down=lo[ii,c0];up[ii,c0]=-1
   score=down-up.max(1);safe=score>1e-12
   flips=(A.argmax(1)!=c0)|(B0.argmax(1)!=c0)
   assert not (safe&flips).any()
   item[str(eps)]=dict(certified=int(safe.sum()),flips_at_bounds=int(flips.sum()),n=n)
  result[g]=item
 return dict(n_possible=n0,n=n,models=result)
def main():
 b=read(1,'10c6180e85ec6d893f128f902da9568d4825835b')
 e=read(2,'db398c6201313831583e1eb98004c5a69d975803')
 D={'__name__':'__replay__'};exec(b,D)
 c,a=D['read']('H1',Path('input'),3600);assert np.all(c<=s(2022))
 z=c<s(2022);c,a=c[z],a[z]
 assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()==D['PIN']
 E={'__name__':'__replay__'};exec(e,E);E['selftest']()
 out={}
 for i in (2018,2020):
  B={'__name__':'__replay__'};exec(b,B);B.update(START=s(i),END=s(i+2))
  z=c<B['END'];out[str(i)]=test(B,E,c[z],a[z],i)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
