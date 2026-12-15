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
     close=float(row[4]);assert np.isfinite(close) and close>0
     out.append(((end+1)//1000,close,count))
 A=np.asarray(out,float);t=A[:,0].astype('int64')
 assert (np.diff(t)>0).all() and t[0]>s(2020) and t[-1]<=s(2022)
 assert partial==3
 return t,A[:,1:],pins,rejected
def fields(e,px,t,h,lag):
 w=t[:,None]-(np.arange(5,1,-1)[None,:]+lag)*h
 assert (w<=t[:,None]-2*h).all()
 p=np.minimum(np.searchsorted(e,w),len(e)-1)
 a=px[p];ok=(e[p]==w).all(1)&np.isfinite(a).all(1)&(a>0).all(1)
 return abs(np.diff(np.log(np.where(ok[:,None],a,1)),axis=1)),ok
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=(t>=s(2020))&(t<s(2021))&ok&valid
 test=test&valid
 src=(t>=s(2020))&(t<B['END'])&ok&valid
 i=np.flatnonzero(test); th=t[i]-h
 e,ev,_,_=B['SOURCE']
 a0,m0=fields(c,a[:,3],t,h,0);a1,m1=fields(e,ev[:,0],t,h,0);a2,m2=fields(e,ev[:,0],t,h,24)
 common=m0&m1&m2
 for j in i[::173]:
  k=np.searchsorted(e,t[j]-2*h,side='right')
  f2,o2=fields(e[:k],ev[:k,0],t[j:j+1],h,0)
  assert o2[0]==m1[j] and np.array_equal(f2[0],a1[j])
 cut0=np.median(a0[train&common]);cut1=np.median(a1[train&common])
 sign0=(a0>cut0).sum(1);sign1=(a1>cut1).sum(1);sign2=(a2>cut1).sum(1)
 labels=np.digitize(amp,np.quantile(amp[train],[.2,.4,.6,.8]),right=True)
 z=np.eye(5,dtype=int)[labels]*src[:,None]
 lo=np.searchsorted(t,th-90*86400,side='right'); hi=np.searchsorted(t,th,side='right')
 assert (hi<=i).all() and (t[hi-1]<=th).all()
 def agg(mask):
  C=np.vstack([np.zeros((1,5),int),np.cumsum(z*mask[:,None],axis=0)])
  return C[hi]-C[lo]
 norm=lambda x:x/x.sum(1,keepdims=True)
 R=norm(agg(np.ones(len(t),bool))+2);P={'freq':R}
 for n,qx in [('BITSTAMP',sign0),('BINANCE',sign1),('BINANCE_LAG24',sign2)]:
  C=np.stack([agg((qx==j)&common) for j in range(4)],1)[np.arange(len(i)),qx[i]]
  P[n]=norm(C*common[i,None]+64*R)
 P['fusion']=(P['BITSTAMP']+P['BINANCE'])/2
 mid=np.searchsorted(t,th-45*86400,side='right')
 parity=(t//h)%2
 def paired(cuts,title):
  arr=[]
  for jx,jy,mask in cuts:
   items=[]
   for j in range(4):
    Z=np.vstack([np.zeros((1,5),int),np.cumsum(z*((sign0==j)&common&mask)[:,None],0)])
    items.append(Z[jy]-Z[jx])
   C=np.stack(items,1)[np.arange(len(i)),sign0[i]]*common[i,None]
   arr.append(C)
  whole=np.stack([agg((sign0==j)&common) for j in range(4)],1)[np.arange(len(i)),sign0[i]]*common[i,None]
  np.testing.assert_array_equal(arr[0]+arr[1],whole)
  P[title]=(norm(arr[0]+32*R)+norm(arr[1]+32*R))/2
 allmask=np.ones(len(t),bool)
 paired([(lo,mid,allmask),(mid,hi,allmask)],'split45')
 paired([(lo,hi,parity==0),(lo,hi,parity==1)],'split_even')
 M=t[i].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 den=A.sum(1)[J].sum(1)
 def ci(d):return np.quantile((A@d)[J].sum(1)/den,[.025,.975]).tolist()
 stats={};loss={}
 for n,P0 in P.items():
  L=((np.cumsum(P0,axis=1)[:,:4]-(labels[i,None]<=np.arange(4)))**2).mean(1)
  loss[n]=L
  stats[n]=dict(RPS=float(L.mean()),logloss=float(-np.log(P0[np.arange(len(i)),labels[i]]).mean()))
 out={}
 for a,b in [('BITSTAMP','fusion'),('split45','fusion'),('split_even','fusion'),('BINANCE','fusion'),('BITSTAMP','split45'),('BITSTAMP','split_even')]:
  diff=loss[a]-loss[b];out[a+'>'+b]=dict(gain=float(diff.mean()),CI=ci(diff))
 return dict(n=len(i),covered=int(common[i].sum()),state_equal=int((common[i]&(sign0[i]==sign1[i])).sum()),stats=stats,contrasts=out)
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
