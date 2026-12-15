from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def feed(path):
 from zipfile import ZipFile
 from io import BytesIO
 import csv
 out=[];pins={};rejected={};partial=0
 holes={s('2021-04-20T05'),s('2021-04-25T09'),s('2021-08-13T07')}
 for y in (2020,2021):
  for m in range(1,13):
   p=path/f"BTCUSDT-1h-{y}-{m:02d}.zip"; blob=p.read_bytes()
   pin=Path(str(p)+".CHECKSUM").read_text().split()[0]
   assert sha256(blob).hexdigest()==pin
   pins[p.name]=pin
   with ZipFile(BytesIO(blob)) as z:
    names=z.namelist();assert len(names)==1
    for row in csv.reader(z.read(names[0]).decode('utf-8-sig').splitlines()):
     stamp=int(row[0]); end=int(row[6])
     if end!=stamp+3599999 or stamp%3600000:
      rejected[p.name]=1+rejected.get(p.name,0);continue
     if (end+1)//1000 in holes:partial+=1;continue
     volume=float(row[5]); count=int(row[8]); assert volume>=0 and count>=0
     out.append(((end+1)//1000,volume,count))
 A=np.asarray(out,float);t=A[:,0].astype('int64')
 assert (np.diff(t)>0).all() and t[0]>s(2020) and t[-1]<=s(2022)
 assert partial==3
 return t,A[:,1:],pins,rejected
def fields(e,ev,t,h,q):
 w=t[:,None]-np.arange(25,1,-1)[None,:]*h
 assert (w<=t[:,None]-2*h).all()
 p=np.minimum(np.searchsorted(e,w),len(e)-1)
 bits=ev[p,1]>q; N=bits.sum(1)
 ok=(e[p]==w).all(1)&(N>=6)
 marks=np.sort(np.where(bits,np.arange(24),24),axis=1)[:,:6]
 dt=np.diff(marks,axis=1)
 dec=lambda x:(1+np.sign(x[:,1]-x[:,0])).astype(int)*3+(1+np.sign(x[:,3]-x[:,2])).astype(int)
 return dict(clock=dec(dt[:,:4]),reverse=dec(dt[:,1:]),density=N,span=dt[:,:4].sum(1)),ok
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=(t>=s(2020))&(t<s(2021))&ok&valid
 test=test&valid
 src=(t>=s(2020))&(t<B['END'])&ok&valid
 i=np.flatnonzero(test); th=t[i]-2*h
 e,ev,_,_=B['SOURCE']
 K=s(2020);E=s(2021)
 thr=np.quantile(ev[(e>K)&(e<E),1],2/3)
 sig,seen=fields(e,ev,t,h,thr)
 for j in i[::173]:
  k=np.searchsorted(e,t[j]-2*h,side='right')
  f2,o2=fields(e[:k],ev[:k],t[j:j+1],h,thr)
  assert o2[0]==seen[j]
  if o2[0]:assert all(f2[n][0]==sig[n][j] for n in sig)
 F=lambda n:np.digitize(sig[n],np.quantile(sig[n][train&seen],[1/3,2/3]),right=True)
 sig['bare']=3*F('density')+F('span')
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
  g=sd if n=='global' else 9*sd+sig[n]
  arm=src if n=='global' else src&seen
  update=np.zeros(len(i)); k=n=='global' or seen[i]
  for l in np.unique(g):
   m=arm&(g==l)
   cum=np.r_[0,np.cumsum(r*m)]; count=np.r_[0,np.cumsum(m)]; select=(g[i]==l)&k
   update[select]=.5*(cum[hi]-cum[lo])[select]/(100+(count[hi]-count[lo])[select])
  Q=np.clip(q[i]+update,0,1); z=(Q>p[i])==yy;hit[n]=z.astype(int)
  d=hit[n]-b.astype(int)
  stats[n]=dict(BA=ba(z),gain=ba(d),CI=ci(d),Brier=float(np.mean((Q-yy)**2)),common_BA=float(50*(z[yy & seen[i]].mean()+z[~yy & seen[i]].mean())),repair=int((z&~b).sum()),harm=int((b&~z).sum()))
 return dict(n=len(i),covered=int(seen[i].sum()),phase_equal=int(((sig['clock']==sig['reverse'])&seen)[i].sum()),CUT_common=float(50*(b[yy & seen[i]].mean()+b[~yy & seen[i]].mean())),CUT=ba(b),CUT_Brier=float(np.mean((q[i]-yy)**2)),arms=stats,
   versus_reverse=ba(hit['clock']-hit['reverse']),versus_reverse_CI=ci(hit['clock']-hit['reverse']))
def main():
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
 a={'__name__':'__replay__'};exec(b,a)
 c,d=a['read']('H1',Path('input'),3600);assert np.all(c<=s(2022))
 use=c<s(2022);c,d=c[use],d[use]
 assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==a['PIN']
 out={}
 source=feed(Path(sys.argv[2]));out['sources']=source[2];out['rejected_nonstandard_close']=source[3]
 for u,v in [('2021-01-01','2021-07-01'),('2021-07-01','2022-01-01')]:
  a={'__name__':'__replay__'};exec(b,a);a.update(START=s(u),END=s(v),TRAINLOW=s(2020),SOURCE=source)
  k=c<a['END'];out[u]=run(a,c[k],d[k])
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
