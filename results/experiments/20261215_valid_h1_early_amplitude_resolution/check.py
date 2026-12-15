from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def norm(C):
 C=C.reshape(-1,2,5)
 return (C/C.sum(2,keepdims=True)).reshape(-1,10)
def signature(t, bits, ok, h):
 want=t[:,None]-np.array([4,3,2])[None,:]*h
 loc=np.searchsorted(t,want)
 loc=np.minimum(loc,len(t)-1)
 good=((t[loc]==want)&ok[loc]).all(1)
 b=bits[loc]
 return np.where(good,b@np.array([4,2,1]),-1),np.where(good,b.sum(1),-1)
def fixture():
 t=np.arange(12)
 b=np.array([1,0,0,0,0,0,0,0,0,0,0,0])
 c=b.copy(); c[0],c[2]=0,1
 x=signature(t,b,np.ones(12,bool),1); y=signature(t,c,np.ones(12,bool),1)
 assert x[0][4]==4 and y[0][4]==1 and x[1][4]==y[1][4]==1
 b[8:]=1-b[8:]
 assert all(np.array_equal(a[:9],j[:9]) for a,j in zip(x,signature(t,b,np.ones(12,bool),1)))
def run(B,t,a):
 h=3600
 j,jok=B['exact'](t,t-h)
 ok=jok&np.isfinite(a[:,3])&np.isfinite(a[j,3])&(a[:,3]>0)&(a[j,3]>0)
 data=np.zeros(len(t))
 data[ok]=abs(np.log(a[ok,3]/a[j[ok],3]))
 train=ok&(t>=s(2014))&(t<s(2015)-h)
 test=ok&(t>=s(2015))&(t<s(2017))
 th=t[test]-h; lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert (hi<=np.flatnonzero(test)).all()
 rank=np.digitize(data,np.quantile(data[train],[.2,.4,.6,.8]),right=True)
 _,count=signature(t,(data>np.median(data[train])).astype(int),ok,h)
 z=np.eye(5,dtype=np.int32)[rank]*ok[:,None]
 def agg(mask):
  C=np.vstack([np.zeros((1,5),int),np.cumsum(z*mask[:,None],0)])
  return C[hi]-C[lo]
 Q=agg(np.ones(len(t),bool))+2
 Q=Q/Q.sum(1,keepdims=True)
 idx=count[test];known=idx>=0
 f=np.stack([agg(count==j) for j in range(4)],axis=1)
 P=f[np.arange(len(th)),idx.clip(0)]*known[:,None]+64*Q
 P=P/P.sum(1,keepdims=True)
 cut=rank[test,None]<=np.arange(4)[None,:]
 rp=lambda A:((np.cumsum(A,axis=1)[:,:4]-cut)**2).mean(1)
 d=rp(Q)-rp(P)
 m=t[test].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([m==x for x in np.unique(m)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 CI=np.quantile((A@d)[J].sum(1)/A.sum(1)[J].sum(1),[.025,.975])
 gather=np.arange(len(th)); Il=rank[test]
 np.testing.assert_allclose(d.mean(),.009381049693271281,rtol=0,atol=1e-12)
 tests={}
 for step in (1e-4,1e-3):
  v=np.zeros(len(t)); v[ok]=abs(np.rint(np.log(a[ok,3])/step)-np.rint(np.log(a[j[ok],3])/step))*step
  _,count2=signature(t,(v>np.median(data[train])).astype(int),ok,h)
  idx2=count2[test]; valid2=idx2>=0
  np.testing.assert_array_equal(valid2,known)
  G=np.stack([agg(count2==l) for l in range(4)],axis=1)
  R=G[np.arange(len(th)),idx2.clip(0)]*valid2[:,None]+64*Q
  R=R/R.sum(1,keepdims=True)
  x=rp(Q)-rp(R); dz=x-d
  bands=lambda dd:np.quantile((A@dd)[J].sum(1)/A.sum(1)[J].sum(1),[.025,.975]).tolist()
  tests[str(step)]=dict(changed=int((idx2!=idx).sum()),score=float(rp(R).mean()),gain=float(x.mean()),CI=bands(x),
                         vs_original=float(dz.mean()),vs_original_CI=bands(dz))
 return dict(tests=tests,n=len(th),known=int(known.sum()),train=int(train.sum()),base=float(rp(Q).mean()),context=float(rp(P).mean()),
    gain=float(d.mean()),CI=CI.tolist(),baseline_logloss=float(-np.log(Q[gather,Il]).mean()),context_logloss=float(-np.log(P[gather,Il]).mean()))
def main():
 fixture()
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
 a={'__name__':'__replay__'};exec(b,a)
 c,d=a['read']('H1',Path('input'),3600);assert np.all(c<=s(2022))
 use=c<s(2022);c,d=c[use],d[use]
 assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==a['PIN']
 print(json.dumps(run(a,c,d),indent=2))
if __name__=='__main__':main()
