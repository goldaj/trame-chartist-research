from pathlib import Path
from hashlib import sha1,sha256
import sys,json,numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def read(i,sha):
 f=Path(sys.argv[i]).read_bytes()
 assert sha1(f'blob {len(f)}\0'.encode()+f).hexdigest()==sha
 return f
def normalize(C):
 C=C.reshape(-1,2,2)
 return (C/C.sum(2,keepdims=True)).reshape(-1,4)
def run(B,E,c,a,s0):
 t,h,y,q,p,test,ok,train,F,amp,valid=B['load_all']('H1',c,a)
 train=train&(t>=s(s0-1))&(t<B['START']-h)
 cap=float(np.median(amp[train&valid]))
 to=2*y.astype(int)+(amp>cap).astype(int)
 prev={k:B['exact'](t,t-k*h) for k in (1,2)}
 allvalid=valid&ok
 for j,seen in prev.values():allvalid=allvalid&seen&valid[j]
 test=test&allvalid;train=train&allvalid
 target=to[test]; ix=np.arange(sum(test)); yy=y[test]
 prob=np.clip(q[test],1e-8,1-1e-8)
 sides=np.c_[1-prob,prob][:,:,None]
 M0=t[test].astype('datetime64[s]').astype('datetime64[M]')
 M=np.asarray([M0==k for k in np.unique(M0)],int)
 J=np.random.default_rng(20261215).integers(len(M),size=(2000,len(M)))
 den=M.sum(1)[J].sum(1)
 ci=lambda d:np.quantile((M@d)[J].sum(1)/den,[.025,.975]).tolist()
 def measures(P):
  C=normalize(P)
  Q=(C.reshape(-1,2,2)*sides).reshape(-1,4)
  np.testing.assert_allclose(Q[:,2:].sum(1),prob)
  return (Q.argmax(1)==target).astype(int),-np.log(C[ix,target])
 Z=np.eye(4,dtype=int)[to]*(train|test)[:,None]
 prefix=np.vstack([np.zeros((1,4),int),np.cumsum(Z,0)])
 out={};delta={}
 for k in (1,2):
  end=t[test]-k*h
  lo=np.searchsorted(t,end-90*86400,side='right');hi=np.searchsorted(t,end,side='right')
  assert np.all(hi<=np.flatnonzero(test))
  H,L=measures(prefix[hi]-prefix[lo]+1)
  o=dict(rolling_top1=float(H.mean()),rolling_loss=float(L.mean()))
  for g in ('motion','recurrence'):
   raw=F[g];V=raw[train]
   X=np.c_[np.ones(len(t)),np.clip((raw-V.mean(0))/np.maximum(V.std(0),1e-8),-4,4),
      np.eye(4)[to[prev[k][0]]]]
   W=E['initial'](X[train],to[train])
   O,n=E['online'](t,k*h,X,to,W,test,allvalid,'decaying')
   A,B0=measures(O[test])
   dp=100*(A-H);dl=L-B0;delta[(k,g)]=(dp,dl)
   o[g]=dict(top1=float(A.mean()),loss=float(B0.mean()),delta_top1=float(dp.mean()),top1_CI=ci(dp),
             gain_logloss=float(dl.mean()),loss_CI=ci(dl),updates=n)
  out[str(k)]=o
 shift={g:dict(top1=float((delta[(2,g)][0]-delta[(1,g)][0]).mean()),
          CI=ci(delta[(2,g)][0]-delta[(1,g)][0]),loss=float((delta[(2,g)][1]-delta[(1,g)][1]).mean()),
          loss_CI=ci(delta[(2,g)][1]-delta[(1,g)][1])) for g in ('motion','recurrence')}
 hit=(q[test]>p[test])==yy
 return dict(n=int(sum(test)),cut=float(50*(hit[yy].mean()+hit[~yy].mean())),delay=out,contrast=shift)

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
  z=c<B['END'];out[str(i)]=run(B,E,c[z],a[z],i)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
