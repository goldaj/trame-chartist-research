from pathlib import Path
from hashlib import sha1,sha256
import sys,json
from guard import audit
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def raw(c,a,t,h):
 w=t[:,None]-np.arange(10,1,-1)[None,:]*h
 assert (w[:,-1]==t-2*h).all()
 audit(t,w,h)
 j=np.minimum(np.searchsorted(c,w),len(c)-1)
 px=a[j,3];vc=a[j[:,1:],4]
 ok=(c[j]==w).all(1)&np.isfinite(px).all(1)&(px>0).all(1)&np.isfinite(vc).all(1)&(vc>=0).all(1)
 g=np.diff(np.log(np.where(ok[:,None],px,1)),axis=1);v=np.where(ok[:,None],vc,0)
 return g,v,ok
def race(g,v,x,y):
 p=np.abs(g.cumsum(1))>=x; m=v.cumsum(1)>=y; h=p|m
 j=h.argmax(1); ix=np.arange(len(j))
 kind=np.where(h.any(1),p[ix,j]+2*m[ix,j],0)
 age=np.where(h.any(1),1+j,g.shape[1]+1)
 return kind,age
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-2*h)&valid
 test=test&valid
 src=(train|test)&ok
 i=np.flatnonzero(test); th=t[i]-2*h
 G,V,seen=raw(c,a,t,h)
 x=3*np.median(abs(G[train&seen,-1]));z=7*np.median(V[train&seen,-1]);assert x>0 and z>0
 k,u=race(G,V,x,z);kr,ur=race(G,V[:,::-1],x,z)
 sig={'clock':k,'reverse':kr,'bare':np.digitize(u,[3,5,7])}
 for k0 in i[::173]:
  cut=np.searchsorted(c,t[k0]-2*h,side='right')
  gg,vv,ss=raw(c[:cut],a[:cut],t[k0:k0+1],h)
  assert ss[0]==seen[k0] and np.array_equal(gg[0],G[k0]) and np.array_equal(vv[0],V[k0])
  age=u[k0]
  if age<=8 and age>1: assert race(gg[:,:age-1],vv[:,:age-1],x,z)[0][0]==0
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
  g=sd if n=='global' else 4*sd+sig[n]
  arm=src if n=='global' else src&seen
  update=np.zeros(len(i)); use_cell=n=='global' or seen[i]
  for l in np.unique(g):
   m=arm&(g==l)
   cum=np.r_[0,np.cumsum(r*m)]; count=np.r_[0,np.cumsum(m)]; select=(g[i]==l)&use_cell
   update[select]=.5*(cum[hi]-cum[lo])[select]/(100+(count[hi]-count[lo])[select])
  Q=np.clip(q[i]+update,0,1); z=(Q>p[i])==yy;hit[n]=z.astype(int)
  d=hit[n]-b.astype(int)
  stats[n]=dict(BA=ba(z),gain=ba(d),CI=ci(d),Brier=float(np.mean((Q-yy)**2)),repair=int((z&~b).sum()),harm=int((b&~z).sum()))
 exp=(293,287) if B['START']==s(2018) else (443,461)
 assert (stats['clock']['repair'],stats['clock']['harm'])==exp
 mask=(hit['reverse']!=b).astype(int)+2*(hit['bare']!=b)+4*(hit['global']!=b)
 bins=np.digitize(abs(q[i]-p[i]),np.quantile(abs(q[train]-p[train]),[.2,.4,.6,.8]),right=True)
 grou=((M.astype(int)*2+sd[i])*5+bins)*8+mask
 phase=np.where(u[i]!=ur[i],0,np.where(k[i]!=kr[i],1,2))
 df=hit['clock']!=b;w=np.where(yy,50/yy.sum(),50/(~yy).sum())*(~b)
 rng=np.random.default_rng(20261215); out={}
 for state,name in enumerate(('width','type_only','same')):
  sub=phase==state; elig=(mask==0)&sub
  obs=float(w@(df&elig)); active=0; choices=np.zeros(1000)
  for g0 in np.unique(grou[elig]):
   g=np.flatnonzero(elig&(grou==g0))
   count=df[g].sum()
   if count==0: continue
   if count==len(g):
    choices+=sum(w[g]);continue
   active+=len(g)
   draws=np.argpartition(rng.random((len(choices),len(g))),count-1,axis=1)[:,:count]
   choices+=w[g][draws].sum(1)
  out[name]=dict(n=int(sub.sum()),parent_flips=int((sub&df).sum()),parent_repairs=int((sub&df&~b).sum()),
   unique_flips=int((elig&df).sum()),unique_repairs=int((elig&df&~b).sum()),increment=obs,
   permutable=active,p95=float(np.quantile(choices,.95)),median=float(np.median(choices)),
   at_least=int((choices>=obs-1e-12).sum()))
 return dict(n=len(i),CUT=ba(b),full_oracle=float(ba(b)+w@(df|(mask!=0))),states=out)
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
