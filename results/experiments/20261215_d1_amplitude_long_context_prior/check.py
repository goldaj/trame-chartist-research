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
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('D1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-h)&valid
 test=test&valid
 src=(train|test)&ok
 levels=np.quantile(amp[train],[.2,.4,.6,.8]); mid=np.median(amp[train]); rank=np.digitize(amp,levels,right=True)
 tok=5*y.astype(int)+rank
 order,count=signature(t,(amp>np.median(amp[train])).astype(int),src,h)
 count=np.where(count>=0,(count>=2).astype(int),-1)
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
 U=X.reshape(-1,2,5).sum(1)+16*P['unsigned'][:,:5]
 P['unsigned_context']=np.tile(U/U.sum(1,keepdims=True),(1,2))
 midnight=c%86400==0;c,a=c[midnight],a[midnight]
 j,ss=B['exact'](c,c-h)
 raw=np.zeros(len(c))
 V=ss&(a[:,3]>0)&(a[j,3]>0)&np.isfinite(a[:,3])&np.isfinite(a[j,3])
 raw[V]=np.abs(np.log(a[V,3]/a[j[V],3]))
 _,cc=signature(c,(raw>mid).astype(int),V,h)
 cc=np.where(cc>=0,(cc>=2).astype(int),-1)
 rr=np.digitize(raw,levels,right=True)
 counts={}
 for k,past in [('short',c>=B['TRAINLOW']),('long',np.ones(len(c),bool))]:
  use=V&past&(c<B['START']-20*h)&(cc>=0)
  assert c[use].max()<t[test].min()-h
  counts[k]=int(use.sum())
  extra=np.array([np.bincount(rr[use&(cc==j)],minlength=5)+2 for j in range(4)],float)
  extra/=extra.sum(1,keepdims=True)
  prior=np.where(known[:,None],extra[idx.clip(0)],P['unsigned'][:,:5])
  W=X.reshape(-1,2,5).sum(1)+8*P['unsigned'][:,:5]+8*prior
  P[k]=np.tile(W/W.sum(1,keepdims=True),(1,2))

 G=np.stack([np.sum(z*(train&(count==j))[:,None],0) for j in range(4)],axis=0)
 P['context_fixed']=norm(G[idx.clip(0)]*known[:,None]+32*R)
 Q=np.clip(q[test],1e-8,1-1e-8)
 labels=tok[test]; yy=y[test]; i=np.arange(len(th))
 M=t[test].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 den=A.sum(1)[J].sum(1)
 ci=lambda d:np.quantile((A@d)[J].sum(1)/den,[.025,.975]).tolist()
 stats={};loss={};hits={}; rps={}
 for name,v in P.items():
  F=(v.reshape(-1,2,5)*np.c_[1-Q,Q][:,:,None]).reshape(-1,10)
  np.testing.assert_allclose(F[:,5:].sum(1),Q)
  loss[name]=-np.log(F.reshape(-1,2,5).sum(1)[i,rank[test]]);hits[name]=(F.argmax(1)==labels).astype(int)
  Marg=F.reshape(-1,2,5).sum(1)
  C=np.cumsum(Marg,axis=1)[:,:4]
  assert (np.diff(C,axis=1)>=0).all() and (C<=1+1e-12).all()
  E=(C-(rank[test,None]<=np.arange(4)[None,:]))**2
  rps[name]=E.mean(1)
  stats[name]=dict(loss_marginal=float(loss[name].mean()),top1=float(hits[name].mean()),RPS=float(rps[name].mean()),per_cut=E.mean(0).tolist())
 for x,zkey in (('short','unsigned_context'),('long','unsigned_context'),('long','short'),('short','unsigned'),('long','unsigned'),('unsigned_context','unsigned')):
  d=loss[zkey]-loss[x];j=100*(hits[x]-hits[zkey])
  stats[x+'_compare_'+zkey]=dict(RPSgain=float((rps[zkey]-rps[x]).mean()),RPS_CI=ci(rps[zkey]-rps[x]),gain=float(d.mean()),loss_CI=ci(d),top1_points=float(j.mean()),top1_CI=ci(j))
 b=(q[test]>p[test])==yy
 return dict(n=len(th),prior_examples=counts,known=int((order[test]>=0).sum()),twin=float(50*(b[yy].mean()+b[~yy].mean())),stats=stats)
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
