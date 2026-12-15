from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def feed(path,symbol):
 from zipfile import ZipFile
 from io import BytesIO
 import csv
 out=[];pins={};rejected={}
 for y in (2020,2021):
  for m in range(1,13):
   p=path/f"{symbol}-1h-{y}-{m:02d}.zip"; blob=p.read_bytes()
   pin=Path(str(p)+".CHECKSUM").read_text().split()[0]
   assert sha256(blob).hexdigest()==pin
   pins[p.name]=pin
   with ZipFile(BytesIO(blob)) as z:
    names=z.namelist();assert len(names)==1
    for row in csv.reader(z.read(names[0]).decode('utf-8-sig').splitlines()):
     stamp=int(row[0]); end=int(row[6])
     if end!=stamp+3599999 or stamp%3600000:
      rejected[p.name]=1+rejected.get(p.name,0);continue
     volume=float(row[5]); buy=float(row[9]); assert 0<=buy<=volume+1e-10
     out.append(((end+1)//1000,volume,buy))
 A=np.asarray(out,float);t=A[:,0].astype('int64')
 assert (np.diff(t)>0).all() and t[0]>s(2020) and t[-1]<=s(2022)
 return t,A[:,1:],pins,rejected
def fields(e,ev,t,h):
  origin=t-h; step=3600
  assert (origin%h==0).all()
  w=origin[:,None]-np.arange(23,7,-1)[None,:]*step
  assert (w[:,0]%h==step).all() and (w[:,-1]%h==16*step).all() and (w[:,-1]<=origin-8*step).all()
  j=np.minimum(np.searchsorted(e,w),len(e)-1)
  a,b=ev[j].transpose(2,0,1); good=(e[j]==w)&(a>0)
  return np.abs(np.divide(2*b-a,a,out=np.zeros_like(a),where=good)),good
def episode(g):
 for j in range(1,len(g)):
  if g[j] and not g[j-1]:
   for k in range(j+1,len(g)):
    if not g[k]:return j,k
   break
 return None
def token(a,b):
 x,y=episode(a),episode(b)
 if x is None or y is None:return 3,3
 i,j=x;k,l=y
 dur=int(np.digitize((j-i)+(l-k),[4,7]))
 if len({i,j,k,l})<4:return 3,dur
 if j<k or l<i:return 0,dur
 if i<k<l<j or k<i<j<l:return 1,dur
 return 2,dur
def certified(a,b,guard):
 x,y=episode(a),episode(b)
 if x is None or y is None:return 3
 i,j=x;k,l=y
 margin=min(j,l)-max(i,k)
 return 0 if margin < -guard else (1 if margin>guard else 2)
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('D1',c,a)
 train=(t>=s(2020))&(t<s(2021))&ok&valid
 test=test&valid
 src=(t>=s(2020))&(t<B['END'])&ok&valid
 i=np.flatnonzero(test); th=t[i]-2*h
 A,B0=B['SOURCE']
 a0,m0=fields(*A[:2],t,h); a1,m1=fields(*B0[:2],t,h)
 seen=(m0&m1).all(1)
 g0=a0>np.median(a0[train&seen]);g1=a1>np.median(a1[train&seen])
 x=np.asarray([token(a,b) for a,b in zip(g0,g1)])
 z=np.asarray([token(a,b[::-1]) for a,b in zip(g0,g1)])
 C=np.asarray([certified(a,b,0) for a,b in zip(g0,g1)])
 G=np.asarray([certified(a,b,1) for a,b in zip(g0,g1)])
 assert np.all((G==2)|(C==G))
 sig={'clock':C,'reverse':x[:,0],'bare':x[:,1],'guard':G}
 for j in i[::173]:
  for data,g,m in [(A,a0,m0),(B0,a1,m1)]:
   k=np.searchsorted(data[0],t[j]-h-8*3600,side='right')
   gg,mm=fields(data[0][:k],data[1][:k],t[j:j+1],h)
   np.testing.assert_array_equal(mm[0],m[j])
   np.testing.assert_array_equal(gg[0][mm[0]],g[j][mm[0]])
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
 for n in ('clock','reverse','bare','guard','global'):
  g=sd if n=='global' else 4*sd+sig[n]
  arm=src if n=='global' else src&seen
  update=np.zeros(len(i)); k=n=='global' or seen[i]
  for l in np.unique(g):
   m=arm&(g==l)
   cum=np.r_[0,np.cumsum(r*m)]; count=np.r_[0,np.cumsum(m)]; select=(g[i]==l)&k
   update[select]=.5*(cum[hi]-cum[lo])[select]/(20+(count[hi]-count[lo])[select])
  Q=np.clip(q[i]+update,0,1); z=(Q>p[i])==yy;hit[n]=z.astype(int)
  d=hit[n]-b.astype(int)
  stats[n]=dict(BA=ba(z),gain=ba(d),CI=ci(d),Brier=float(np.mean((Q-yy)**2)),common_BA=float(50*(z[yy & seen[i]].mean()+z[~yy & seen[i]].mean())),repair=int((z&~b).sum()),harm=int((b&~z).sum()))
 exp=(7,14) if B['START']==s('2021-01-01') else (6,4)
 assert (stats['reverse']['repair'],stats['reverse']['harm'])==exp
 return dict(n=len(i),covered=int(seen[i].sum()),tokens=np.bincount(C[i][seen[i]],minlength=4).tolist(),guard_tokens=np.bincount(G[i][seen[i]],minlength=4).tolist(),TWIN_common=float(50*(b[yy & seen[i]].mean()+b[~yy & seen[i]].mean())),TWIN=ba(b),TWIN_Brier=float(np.mean((q[i]-yy)**2)),arms=stats,
   versus_old_type=ba(hit['clock']-hit['reverse']),versus_old_type_CI=ci(hit['clock']-hit['reverse']))
def main():
 b=Path(sys.argv[1]).read_bytes()
 assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='10c6180e85ec6d893f128f902da9568d4825835b'
 a={'__name__':'__replay__'};exec(b,a)
 c,d=a['read']('H1',Path('input'),3600);assert np.all(c<=s(2022))
 use=c<s(2022);c,d=c[use],d[use]
 assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==a['PIN']
 out={}
 source=tuple(feed(Path(p),s) for p,s in zip(sys.argv[2:],('ETHBTC','BTCUSDT')));assert len(source)==2
 out['sources']=[d[2] for d in source];out['rejected_nonstandard_close']=[d[3] for d in source]
 for u,v in [('2021-01-01','2021-07-01'),('2021-07-01','2022-01-01')]:
  a={'__name__':'__replay__'};exec(b,a);a.update(START=s(u),END=s(v),TRAINLOW=s(2020),SOURCE=source)
  k=c<a['END'];out[u]=run(a,c[k],d[k])
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
