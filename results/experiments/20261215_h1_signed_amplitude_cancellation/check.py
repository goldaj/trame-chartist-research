from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def s(y):return int(np.datetime64(str(y),'s').astype('int64'))
def run(B,c,a):
 t,h,y,q,p,test,ok,tr,F,amp,valid=B['load_all']('H1',c,a)
 train=tr&(t>=B['TRAINLOW'])&(t<B['START']-h)&valid
 test=test&valid
 s0=np.where(y,1,-1)
 want=t[:,None]-np.array([4,3,2])[None,:]*h
 loc=np.clip(np.searchsorted(t,want),0,len(t)-1)
 good=((t[loc]==want)&valid[loc]).all(1)
 np.testing.assert_array_equal((np.array([[1,1,-1],[1,1,1]])).sum(1),[1,3])
 assert np.all(t[loc[good]]<=t[good,None]-2*h)
 raw=(s0*(amp>np.median(amp[train])))[loc].sum(1)
 cut=q>p
 def fit(v):
  choose=np.zeros(len(v),bool); accepted=0
  for x in range(-3,4):
   for j in (False,True):
    member=good&(v==x)&(cut==j)
    m=member&train
    counts=[int((m&(y==k)).sum()) for k in (False,True)]
    if min(counts)<100:continue
    gain=0.5*sum((np.sum(m&(y==k)&(cut!=y))-np.sum(m&(y==k)&(cut==y)))/counts[k] for k in (False,True))
    if gain>=.02:choose|=member;accepted+=1
  return choose&test,accepted
 M=t[test].astype('datetime64[s]').astype('datetime64[M]')
 A=np.asarray([M==x for x in np.unique(M)],int)
 J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
 yy=y[test]; base=(cut==y)[test]
 den0=(A@(~yy))[J].sum(1);den1=(A@yy)[J].sum(1)
 ba=lambda z:float(50*(z[yy].mean()+z[~yy].mean()))
 out=dict(n=len(yy),context_known=int((good&test).sum()),cut=ba(base))
 cache={}
 for k,v in [('oriented',raw*np.where(cut,1,-1)),('raw',raw),('sign_only',np.clip(s0[loc]@np.array([1,2,1]),-3,3))]:
  ch,n=fit(v);cache[k]=ch
  pred=(cut^ch)[test]==yy
  d=pred.astype(int)-base.astype(int)
  ci=np.quantile(50*((A@(d*yy))[J].sum(1)/den1+(A@(d*~yy))[J].sum(1)/den0),[.025,.975])
  out[k]=dict(ba=ba(pred),changed=int(ch.sum()),repair=int((d==1).sum()),harm=int((d==-1).sum()),accepted=n,CI=ci.tolist())
 assert np.array_equal(cache['raw'],cache['oriented'])
 return out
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
