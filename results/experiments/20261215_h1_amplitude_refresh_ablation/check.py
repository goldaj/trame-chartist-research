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
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-h)&valid
 test=test&valid
 src=(train|test)&ok
 labels=np.digitize(amp,np.quantile(amp[train],[.2,.4,.6,.8]),right=True)
 _,count=signature(t,(amp>np.median(amp[train])).astype(int),src,h)
 i0=np.flatnonzero(test)
 th=t[test]-h
 idx=count[test]; known=idx>=0
 z=np.eye(5,dtype=int)[labels]*src[:,None]
 M=t[test].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 den=A.sum(1)[J].sum(1)
 ci=lambda d:np.quantile((A@d)[J].sum(1)/den,[.025,.975]).tolist()
 R={}; L={}; stats={}
 D=86400
 for n,f in [('hour',th),('day',th//D*D),('week',(th+3*D)//(7*D)*7*D-3*D)]:
  assert (f<=th).all()
  if n=='week': assert ((f//D+3)%7==0).all()
  lo=np.searchsorted(t,f-90*D,side='right'); hi=np.searchsorted(t,f,side='right')
  assert np.all(hi<=i0) and np.all(hi>lo) and (t[hi-1]<=f).all()
  def agg(mask):
   C=np.vstack([np.zeros((1,5),int),np.cumsum(z*mask[:,None],0)])
   return C[hi]-C[lo]
  W=agg(np.ones(len(t),bool))+2
  W=W/W.sum(1,keepdims=True)
  V=np.stack([agg(count==j) for j in range(4)],1)[np.arange(len(th)),idx.clip(0)]*known[:,None]+64*W
  V=V/V.sum(1,keepdims=True)
  for tag,P in [('freq',W),('context',V)]:
   k=n+'_'+tag
   R[k]=((np.cumsum(P,1)[:,:4]-(labels[test,None]<=np.arange(4)))**2).mean(1)
   L[k]=-np.log(P[np.arange(len(th)),labels[test]])
   stats[k]=dict(RPS=float(R[k].mean()),logloss=float(L[k].mean()))
 def gain(a,b):
  d=R[a]-R[b];return dict(gain=float(d.mean()),CI=ci(d),logloss_gain=float((L[a]-L[b]).mean()),quarters={str(m):float(d[Q==m].mean()) for m in np.unique(Q) if str(m)>='2021-01'})
 Q=t[test].astype('datetime64[s]').astype('datetime64[3M]').astype('datetime64[M]')
 b=(q[test]>p[test])==y[test]; yy=y[test]
 return dict(n=len(th),known=int(known.sum()),cut=float(50*(b[yy].mean()+b[~yy].mean())),arms=stats,
  contrasts={a+' vs '+b:gain(a,b) for a,b in [('day_context','hour_context'),('week_context','hour_context')]+[(n+'_freq',n+'_context') for n in ('hour','day','week')]})
def main():
 fixture()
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
