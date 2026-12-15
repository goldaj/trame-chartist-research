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
 rank=np.digitize(amp,np.quantile(amp[train],[.2,.4,.6,.8]),right=True)
 tok=5*y.astype(int)+rank
 order,count=signature(t,(amp>np.median(amp[train])).astype(int),src,h)
 th=t[test]-h; lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert np.all(hi<=np.flatnonzero(test))
 z=np.eye(10,dtype=np.int32)[tok]*src[:,None]
 def agg(mask):
  C=np.vstack([np.zeros((1,10),int),np.cumsum(z*mask[:,None],0)])
  return C[hi]-C[lo]
 allc=agg(np.ones(len(t),bool)); R=norm(allc+1)
 P={'rolling':R}
 J0=(allc.reshape(-1,2,5).sum(1)+2)
 P['unsigned']=np.tile(J0/J0.sum(1,keepdims=True),(1,2))
 idx=count[test]; known=idx>=0
 f=np.stack([agg(count==j) for j in range(4)],axis=1)
 X=f[np.arange(len(th)),idx.clip(0)]*known[:,None]
 P['context_online']=norm(X+32*R)
 U=X.reshape(-1,2,5).sum(1)+64*P['unsigned'][:,:5]
 P['unsigned_context']=np.tile(U/U.sum(1,keepdims=True),(1,2))
 G=np.stack([np.sum(z*(train&(count==j))[:,None],0) for j in range(4)],axis=0)
 P['context_fixed']=norm(G[idx.clip(0)]*known[:,None]+32*R)
 T=t[test];Y=y[test];C=q[test]>p[test]
 lower=np.searchsorted(T,T-2*h-90*86400,side='right')
 upper=np.searchsorted(T,T-2*h,side='right')
 assert (upper<=np.arange(len(T))).all()
 def gate(K,Y0):
  F=np.zeros(len(Y0),bool)
  for k in range(4):
   m=K==k; n=np.r_[0,np.cumsum(m)]; e=np.r_[0,np.cumsum(m&(Y0!=C))]
   N=n[upper]-n[lower]; E=e[upper]-e[lower]
   F|=m&(N>=150)&(100*(E+2)>56*(N+4))
  return F
 M=T.astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 w=lambda d:float(50*(d[Y].mean()+d[~Y].mean()))
 ref=C==Y; out=dict(n=len(T),CUT=w(ref))
 for k,G in [('side',np.zeros(len(T),bool)),('rolling_amplitude',P['unsigned'][:,4]>.25),('context_amplitude',P['unsigned_context'][:,4]>.25)]:
  K=2*C.astype(int)+G
  F=gate(K,Y); zz=Y.copy();mid=len(zz)//2;zz[mid:]=~zz[mid:]
  np.testing.assert_array_equal(F[:mid+1],gate(K,zz)[:mid+1])
  Z=(C^F)==Y;d=Z.astype(int)-ref.astype(int)
  dd=50*((A@(d*Y))[J].sum(1)/(A@Y)[J].sum(1)+(A@(d*~Y))[J].sum(1)/(A@~Y)[J].sum(1))
  out[k]=dict(BA=w(Z),changed=int(F.sum()),repairs=int((d==1).sum()),harm=int((d==-1).sum()),high_state=int(G.sum()),CI=np.quantile(dd,[.025,.975]).tolist())
 return out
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
