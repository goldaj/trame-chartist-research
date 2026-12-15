from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def dist(c,d,t,lag):
  w=t[:,None]-lag-np.arange(24,-1,-1)[None,:]*3600
  j=np.minimum(np.searchsorted(c,w),len(c)-1)
  px=d[j,3]
  good=(c[j]==w).all(1)&np.isfinite(px).all(1)&(px>0).all(1)
  dt=np.diff(np.log(np.where(good[:,None],px,1)),axis=1)
  u=np.c_[np.sqrt((dt**2).sum(1)),abs(dt).max(1),abs(dt.sum(1))]
  u[~good]=np.nan
  return u
def run(B,c,a):
  t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('D1',c,a)
  train=tr&(t>=B['TRAINLOW'])&(t<B['START']-h)&valid
  test=test&valid
  src=(train|test)&ok
  oi=np.flatnonzero(test)
  th=t[oi]-h
  U=dist(c,a,t-h,0)
  V=dist(c,a,t-h,7*h)[:,0]
  for i in oi[::23]:
    j=np.searchsorted(c,t[i]-h,side='right')
    np.testing.assert_array_equal(U[i],dist(c[:j],a[:j],t[i:i+1]-h,0)[0])
  r=np.digitize(amp,np.quantile(amp[train],[.2,.4,.6,.8]),right=True)
  z=np.eye(5,dtype=int)[r]*src[:,None]
  lo=np.searchsorted(t,th-90*h,side='right'); hi=np.searchsorted(t,th,side='right')
  assert np.all(hi<=oi)
  def rolling(z):
    C=np.vstack([np.zeros((1,5),int),z.cumsum(0)])
    return C[hi]-C[lo]
  norm=lambda x: x/x.sum(1,keepdims=True)
  R=norm(rolling(z)+1)
  P={'rolling':R}; coverage={}
  for n,x in zip(('rv','max','daily','rv_lag7'),(*U.T,V)):
    k=np.isfinite(x); g=x>np.median(x[train&k]); coverage[n]=int(k[test].sum())
    zs=np.stack([z*((g==i)&k)[:,None] for i in (0,1)])
    k=k[test,None]; j=g[test].astype(int)
    C=np.stack([rolling(a) for a in zs],1)[np.arange(len(j)),j]
    G=zs[:,train,:].sum(1)[j]
    P[n+'_online']=norm(C*k+8*R);P[n+'_fixed']=norm(G*k+8*R)
  M=t[test].astype('datetime64[s]').astype('datetime64[M]')
  A=np.asarray([M==x for x in np.unique(M)],int)
  J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
  den=A.sum(1)[J].sum(1)
  def ci(d):return np.quantile((A@d)[J].sum(1)/den,[.025,.975]).tolist()
  target=r[test]
  loss={n:((np.cumsum(x,axis=1)[:,:4]-(target[:,None]<=np.arange(4)))**2).mean(1) for n,x in P.items()}
  b=(q[test]>p[test])==y[test]; yy=y[test]
  return dict(n=len(th),coverage=coverage,TWIN=50*(b[yy].mean()+b[~yy].mean()),
     arms={n:dict(RPS=float(e.mean()),gain=float((loss['rolling']-e).mean()),CI=ci(loss['rolling']-e),logloss=float(-np.log(P[n][np.arange(len(target)),target]).mean())) for n,e in loss.items()},
     contrasts={n:dict(gain=float((loss[n]-loss['rv_online']).mean()),CI=ci(loss[n]-loss['rv_online'])) for n in ('rv_fixed','daily_online','rv_lag7_online')})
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
