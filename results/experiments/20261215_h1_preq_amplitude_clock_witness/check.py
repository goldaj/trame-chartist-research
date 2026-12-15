from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def norm(C):
 C=C.reshape(-1,2,2)
 return (C/C.sum(2,keepdims=True)).reshape(-1,4)
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-h)&valid
 test=test&valid
 src=(train|test)&ok
 tok=2*y.astype(int)+(amp>np.median(amp[train])).astype(int)
 origin=t-h; dt=origin.astype('datetime64[s]').astype('datetime64[D]').astype(int)
 phase=(origin%86400)//21600; group=phase*2+((dt+3)%7>=5)
 th=t[test]-h; lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert np.all(hi<=np.flatnonzero(test))
 z=np.eye(4,dtype=np.int32)[tok]*src[:,None]
 def agg(mask):
  C=np.vstack([np.zeros((1,4),int),np.cumsum(z*mask[:,None],0)])
  return C[hi]-C[lo]
 allc=agg(np.ones(len(t),bool)); R=norm(allc+1)
 G=np.broadcast_to(norm(np.sum(z*train[:,None],0)[None,:]+1),(len(th),4))
 P={'fixed':G,'rolling':R}
 for key,var,n in [('session',phase,4),('session_weekend',group,8)]:
  f=np.stack([agg(var==b) for b in range(n)],axis=1)
  P[key]=norm(f[np.arange(len(th)),var[test]]+32*R)
 Q=np.clip(q[test],1e-8,1-1e-8)
 labels=tok[test]; yy=y[test]; i=np.arange(len(th))
 M=t[test].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 den=A.sum(1)[J].sum(1)
 ci=lambda d:np.quantile((A@d)[J].sum(1)/den,[.025,.975]).tolist()
 stats={};loss={};hits={}
 for name,v in P.items():
  F=(v.reshape(-1,2,2)*np.c_[1-Q,Q][:,:,None]).reshape(-1,4)
  np.testing.assert_allclose(F[:,2:].sum(1),Q)
  loss[name]=-np.log(v[i,labels]);hits[name]=(F.argmax(1)==labels).astype(int)
  stats[name]=dict(condloss=float(loss[name].mean()),top1=float(hits[name].mean()))
 for x in ('fixed','session','session_weekend'):
  d=loss['rolling']-loss[x];j=100*(hits[x]-hits['rolling'])
  stats[x+'_compare_rolling']=dict(gain=float(d.mean()),loss_CI=ci(d),top1_points=float(j.mean()),top1_CI=ci(j))
 b=(q[test]>p[test])==yy
 return dict(n=len(th),cut=float(50*(b[yy].mean()+b[~yy].mean())),stats=stats)
def main():
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
 a={'__name__':'__replay__'};exec(b,a)
 c,d=a['read']('H1',Path('input'),3600);assert np.all(c<=s(2022))
 use=c<s(2022);c,d=c[use],d[use]
 assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==a['PIN']
 out={}
 for u in (2018,2020):
  a={'__name__':'__replay__'};exec(b,a);a.update(START=s(u),END=s(u+2),TRAINLOW=s(u-1))
  k=c<a['END'];out[str(u)]=run(a,c[k],d[k])
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
