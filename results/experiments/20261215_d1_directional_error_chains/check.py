from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def chain(t,y,sd,h,src,same,lag):
 out=np.full(len(t),-1)
 lower=np.searchsorted(t,t-30*h,side='left')
 upper=np.searchsorted(t,t-(2+lag)*h,side='right')
 for j in range(len(t)):
  k=np.arange(lower[j],upper[j])
  k=k[src[k] & ((sd[k]==sd[j]) if same else True)][-3:]
  if len(k)==3:
   assert k[-1]<j and t[k[-1]]<=t[j]-(2+lag)*h
   out[j]=np.count_nonzero(y[k]!=sd[k])
 return out
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('D1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-2*h)&valid
 test=test&valid
 src=(train|test)&ok
 i=np.flatnonzero(test); th=t[i]-2*h
 sd=(q>p).astype(int);sig={}
 for n,same,lag in [('clock',True,0),('reverse',True,7),('bare',False,0)]:
  sig[n]=chain(t,y,sd,h,src,same,lag)
  k=np.flatnonzero(test)[len(np.flatnonzero(test))//2]
  yy=y.copy();yy[k:]=~yy[k:]
  np.testing.assert_array_equal(sig[n][:k+1],chain(t,yy,sd,h,src,same,lag)[:k+1])
 lo=np.searchsorted(t,th-180*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert (hi<=i).all() and (t[hi-1]<=th).all()
 sd=(q>p).astype(int);r=y-q
 M=t[i].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int); yy=y[i]; b=sd[i]==yy
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 den1=(A@yy)[J].sum(1);den0=(A@~yy)[J].sum(1)
 def ba(d):return 50*(d[yy].mean()+d[~yy].mean())
 def ci(d):return np.quantile(50*((A@(d*yy))[J].sum(1)/den1+(A@(d*~yy))[J].sum(1)/den0),[.025,.975]).tolist()
 stats={};hit={}
 for n in ('clock','reverse','bare','global'):
  g=sd if n=='global' else 4*sd+sig[n].clip(0)
  arm=src if n=='global' else src&(sig[n]>=0)
  update=np.zeros(len(i)); k=n=='global' or (sig[n][i]>=0)
  for l in np.unique(g):
   m=arm&(g==l)
   cum=np.r_[0,np.cumsum(r*m)]; count=np.r_[0,np.cumsum(m)]; select=(g[i]==l)&k
   update[select]=.5*(cum[hi]-cum[lo])[select]/(20+(count[hi]-count[lo])[select])
  Q=np.clip(q[i]+update,0,1); z=(Q>p[i])==yy;hit[n]=z.astype(int)
  d=hit[n]-b.astype(int)
  stats[n]=dict(BA=ba(z),gain=ba(d),CI=ci(d),Brier=float(np.mean((Q-yy)**2)),repair=int((z&~b).sum()),harm=int((b&~z).sum()))
 return dict(n=len(i),covered={n:int((z[i]>=0).sum()) for n,z in sig.items()},TWIN=ba(b),TWIN_Brier=float(np.mean((q[i]-yy)**2)),arms=stats,
   versus_reverse=ba(hit['clock']-hit['reverse']),versus_reverse_CI=ci(hit['clock']-hit['reverse']))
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
