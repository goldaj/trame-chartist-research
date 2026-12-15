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
 phase=((t-h)//h)%24
 test=test&np.isin(phase,[0,4,8,12,16,20])
 th=t[test]-h; lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert np.all(hi<=np.flatnonzero(test))
 z=np.eye(10,dtype=np.int32)[tok]*src[:,None]
 def agg(mask):
  C=np.vstack([np.zeros((1,10),int),np.cumsum(z*mask[:,None],0)])
  return C[hi]-C[lo]
 P={};support={}
 idx=count[test]; known=idx>=0
 for key in ('dense','thin','rotated'):
  allc=np.zeros((len(th),5)); cell=allc.copy()
  for k in (0,4,8,12,16,20):
   G=np.ones(len(t),bool) if key=='dense' else phase==k if key=='thin' else phase==(k+(t-h)//86400)%24
   targets=phase[test]==k
   allc[targets]=agg(G)[targets].reshape(-1,2,5).sum(1)
   f=np.stack([agg(G&(count==j)) for j in range(4)],axis=1)
   cell[targets]=f[np.arange(len(th)),idx.clip(0)][targets].reshape(-1,2,5).sum(1)*known[targets,None]
  support[key]=float(allc.sum(1).mean())
  J0=allc+2;J0=J0/J0.sum(1,keepdims=True)
  P[key]=np.tile(J0,(1,2))
  U=cell+16*J0
  P[key+'_context']=np.tile(U/U.sum(1,keepdims=True),(1,2))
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
 for x,zkey in (('dense_context','dense'),('thin_context','thin'),('dense_context','thin_context'),('rotated_context','rotated')):
  d=loss[zkey]-loss[x];j=100*(hits[x]-hits[zkey])
  stats[x+'_compare_'+zkey]=dict(RPSgain=float((rps[zkey]-rps[x]).mean()),RPS_CI=ci(rps[zkey]-rps[x]),gain=float(d.mean()),loss_CI=ci(d),top1_points=float(j.mean()),top1_CI=ci(j))
 D=rps['dense']-rps['dense_context']; T=rps['thin']-rps['thin_context']
 stats['interaction']=dict(estimate=float((D-T).mean()),CI=ci(D-T),phase={str(k):[float(D[phase[test]==k].mean()),float(T[phase[test]==k].mean())] for k in (0,4,8,12,16,20)})
 b=(q[test]>p[test])==yy
 V=rps['rotated']-rps['rotated_context']
 stats['rot_vs_dense']=dict(diff=float((V-D).mean()),CI=ci(V-D))
 stats['rot_vs_fixed']=dict(diff=float((V-T).mean()),CI=ci(V-T))
 return dict(support=support,n=len(th),known=int((order[test]>=0).sum()),cut=float(50*(b[yy].mean()+b[~yy].mean())),stats=stats)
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
