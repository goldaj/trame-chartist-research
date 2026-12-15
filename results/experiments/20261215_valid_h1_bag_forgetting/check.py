from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def norm(C):
 C=C.reshape(-1,2,2)
 return (C/C.sum(2,keepdims=True)).reshape(-1,4)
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
 tok=2*y.astype(int)+(amp>np.median(amp[train])).astype(int)
 order,count=signature(t,tok%2,src,h)
 th=t[test]-h; lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert np.all(hi<=np.flatnonzero(test))
 z=np.eye(4,dtype=np.int32)[tok]*src[:,None]
 F0=(t>B['START']-90*86400)&train
 assert t[F0].max()<B['START']
 def agg(mask):
  C=np.vstack([np.zeros((1,4),int),np.cumsum(z*mask[:,None],0)])
  return C[hi]-C[lo],np.sum(z*(F0&mask)[:,None],axis=0),C[hi]-C[lo[0]]
 R,G,E=agg(np.ones(len(t),bool))
 P0=np.broadcast_to(norm(G[None,:]+1),(len(th),4))
 P1=norm(R+1)
 idx=count[test]; known=idx>=0
 pairs=[agg(count==b) for b in range(4)]
 A=np.stack([a for a,_,_ in pairs],axis=1)[np.arange(len(th)),idx.clip(0)]*known[:,None]
 G=np.stack([b for _,b,_ in pairs],axis=0)[idx.clip(0)]*known[:,None]
 X=np.stack([e for _,_,e in pairs],axis=1)[np.arange(len(th)),idx.clip(0)]*known[:,None]
 np.testing.assert_array_equal(A[0],X[0])
 sm=np.minimum(1,R.sum(1)/np.maximum(E.sum(1),1))
 assert np.all(t[hi-1]<=th)
 P={'fixed':norm(G+32*P1),'rolling':norm(A+32*P1),
    'expand':norm(X+32*P1),'expand_weight':norm(X*sm[:,None]+32*P1)}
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
 for x,zkey in (('rolling','expand'),('rolling','expand_weight'),('expand','fixed')):
  d=loss[zkey]-loss[x];j=100*(hits[x]-hits[zkey])
  stats[x+'_compare_'+zkey]=dict(gain=float(d.mean()),loss_CI=ci(d),top1_points=float(j.mean()),top1_CI=ci(j))
 b=(q[test]>p[test])==yy
 return dict(n=len(th),known=int((order[test]>=0).sum()),cut=float(50*(b[yy].mean()+b[~yy].mean())),stats=stats)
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
