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
 for x,zkey in (('rolling','unsigned'),('context_online','unsigned'),('context_online','rolling'),('context_fixed','rolling'),('context_online','context_fixed'),('unsigned_context','unsigned'),('context_online','unsigned_context')):
  d=loss[zkey]-loss[x];j=100*(hits[x]-hits[zkey])
  stats[x+'_compare_'+zkey]=dict(RPSgain=float((rps[zkey]-rps[x]).mean()),RPS_CI=ci(rps[zkey]-rps[x]),gain=float(d.mean()),loss_CI=ci(d),top1_points=float(j.mean()),top1_CI=ci(j))
 expected=.19115296803652967 if B['START']==s(2018) else .17831050228310502
 np.testing.assert_allclose(stats['context_online']['top1'],expected)
 b=(q[test]>p[test])==yy
 Delta=rps['unsigned']-rps['unsigned_context']
 V=M.astype(int)
 day=t[test]//86400
 exp=.008727308876557791 if B['START']==s(2018) else .004107292782313427
 np.testing.assert_allclose(Delta.mean(),exp,rtol=0,atol=1e-12)
 robust={}
 for key,bins in [('week',(day+3)//7),('month',V),('quarter',V//3)]:
  _,I=np.unique(bins,return_inverse=True)
  W=np.bincount(I);N=np.bincount(I,weights=Delta)
  J0=np.random.default_rng(20261215).integers(len(W),size=(2000,len(W)))
  bs=N[J0].sum(1)/W[J0].sum(1)
  row=dict(blocks=len(W),CI=np.quantile(bs,[.025,.975]).tolist(),block_min=int(W.min()),block_max=int(W.max()))
  if key=='month':np.testing.assert_allclose(row['CI'],ci(Delta))
  if key=='quarter':
   row['quarter_gain']=(N/W).tolist()
   row['omit_one'] = ((N.sum()-N)/(W.sum()-W)).tolist()
  robust[key]=row
 return dict(robust=robust,n=len(th),known=int((order[test]>=0).sum()),cut=float(50*(b[yy].mean()+b[~yy].mean())),stats=stats)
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
