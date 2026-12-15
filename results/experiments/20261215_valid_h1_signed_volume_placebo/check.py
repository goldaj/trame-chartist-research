from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def fields(c,a,t,h):
 w=t[:,None]-np.arange(8,1,-1)[None,:]*h
 j=np.minimum(np.searchsorted(c,w),len(c)-1)
 px=a[j,3];vc=a[j[:,1:],4]
 ok=(c[j]==w).all(1)&np.isfinite(px).all(1)&(px>0).all(1)&np.isfinite(vc).all(1)&(vc>=0).all(1)
 g=np.sign(np.diff(np.where(ok[:,None],px,1),axis=1)); v=np.where(ok[:,None],vc,0); vt=v.sum(1)
 m=g.mean(1)
 f=lambda V: np.divide((g*V).sum(1),vt,out=m.copy(),where=vt>0)-m
 return {'clock':f(v),'reverse':f(v[:,::-1]),'bare':m},ok
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-2*h)&valid
 test=test&valid
 src=(train|test)&ok
 i=np.flatnonzero(test); th=t[i]-2*h
 sig,seen=fields(c,a,t,h)
 for j in i[::173]:
  k=np.searchsorted(c,t[j]-2*h,side='right')
  f2,o2=fields(c[:k],a[:k],t[j:j+1],h)
  assert o2[0]==seen[j]
  assert all(f2[n][0]==sig[n][j] for n in sig)
 lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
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
  g=sd if n=='global' else 3*sd+np.digitize(sig[n],np.quantile(sig[n][train&seen],[1/3,2/3]),right=True)
  arm=src if n=='global' else src&seen
  update=np.zeros(len(i)); k=n=='global' or seen[i]
  for l in np.unique(g):
   m=arm&(g==l)
   cum=np.r_[0,np.cumsum(r*m)]; count=np.r_[0,np.cumsum(m)]; select=(g[i]==l)&k
   update[select]=.5*(cum[hi]-cum[lo])[select]/(100+(count[hi]-count[lo])[select])
  Q=np.clip(q[i]+update,0,1); z=(Q>p[i])==yy;hit[n]=z.astype(int)
  d=hit[n]-b.astype(int)
  stats[n]=dict(BA=ba(z),gain=ba(d),CI=ci(d),Brier=float(np.mean((Q-yy)**2)),repair=int((z&~b).sum()),harm=int((b&~z).sum()))
 exp=(293,298) if B['START']==s(2018) else (464,511)
 assert (stats['clock']['repair'],stats['clock']['harm'])==exp
 mask=(hit['reverse']!=b).astype(int)+2*(hit['bare']!=b)+4*(hit['global']!=b)
 bins=np.digitize(abs(q[i]-p[i]),np.quantile(abs(q[train]-p[train]),[.2,.4,.6,.8]),right=True)
 grou=((M.astype(int)*2+sd[i])*5+bins)*8+mask
 df=hit['clock']!=b
 elig=(mask==0)
 w=np.where(yy,50/yy.sum(),50/(~yy).sum())*(~b)
 obs=float(w@(df&elig))
 groups=[np.flatnonzero(grou==j) for j in np.unique(grou[elig])]
 groups=[g for g in groups if df[g].any() and not df[g].all()]
 rng=np.random.default_rng(20261215)
 origin=df.copy(); active=sum(map(len,groups)); choices=np.zeros(1000)
 for k in range(len(choices)):
  z=origin.copy()
  for g in groups:
   assert elig[g].all()
   z[g]=rng.permutation(origin[g])
  assert (z&elig).sum()==(origin&elig).sum()
  choices[k]=w@(elig&z)
 return dict(n=len(i),CUT=ba(b),oracle_menu=float(ba(b)+w@(df|~elig)),
   oracle_without=float(ba(b)+w@~elig),unique_eligible_flips=int((elig&df).sum()),
   unique_repairs=int((elig&df&~b).sum()),increment=obs,permutable=active,
   p95=float(np.quantile(choices,.95)),median=float(np.median(choices)),
   at_least=int((choices>=obs-1e-12).sum()))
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
