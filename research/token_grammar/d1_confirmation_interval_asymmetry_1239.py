import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import triscope as tr
D=86400000;H=3600000
def tapes(o,h,r):
 first=np.searchsorted(r,o-D,side="right");last=np.searchsorted(r,o,side="right")
 if first==0 or last==len(r) or last-first<30:return None
 w=r[first:last];k=h[first:last]
 if not (np.diff(k)==1).all() or w[0]-(o-D)>3*H or o-w[-1]>3*H:return None
 return w
def parts(w,a,edge,shift=0):
 g=np.diff(w);weights=np.roll(g,shift) if shift else g
 half=w[:-1]<a-D//2
 if min(half.sum(),(~half).sum())<12:return None
 f=weights>edge
 mix=float(f[~half].mean()-f[half].mean())
 return [len(w)/144,(a-w[-1])/H,float(f.mean()),mix]
def main():
 raw=Path('exotic393/private/tape.csv').read_bytes();assert sha256(raw).hexdigest()==PIN
 book,amb=parse(raw);assert not amb and len(book)==72693
 h=np.array(sorted(book));times=np.array([book[i] for i in h])
 keep=(h[6:]-h[:-6])==6;v=times[6:][keep]+H; hh=h[:-6][keep]
 assert np.all(np.diff(v)>=0)
 f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
 d,pin=tr.daily_record(Path('.'),38);t,y,p,q=[d[k] for k in ('t','y','prior','additive')]
 ht,hx=read('H1',f,tr.H1);j=np.searchsorted(ht,t)
 assert len(t)==1826 and t.max()<tr.END and np.array_equal(ht[j],t)
 assert np.array_equal(ht[j-24],t-tr.DAY) and np.array_equal(y,hx[j,3]>hx[j-24,3])
 o=(t-tr.DAY)*1000;s=lambda a:int(np.datetime64(a,'ms').astype('int64'))
 W=[tapes(a,hh,v) for a in o]
 L=[tapes(a-D,hh,v) for a in o]
 ok=np.array([k is not None and l is not None and min(sum(k[:-1]<a-D//2),sum(k[:-1]>=a-D//2),sum(l[:-1]<a-3*D//2),sum(l[:-1]>=a-3*D//2))>=12 for k,l,a in zip(W,L,o)])
 train=ok&(o>=s('2020-01-01'))&(t*1000<s('2020-07-01')-20*D)
 mon=ok&(o>=s('2020-07-01'))&(o<s('2020-12-01'))
 assert train.sum()>=90 and mon.sum()>100
 edge=float(np.quantile(np.concatenate([np.diff(W[i]) for i in np.flatnonzero(train)]),.9))
 X=np.zeros((len(t),4));R=X.copy();Lx=X.copy()
 for i in np.flatnonzero(ok):
  X[i]=parts(W[i],o[i],edge);R[i]=parts(W[i],o[i],edge,max(1,len(W[i])//4));Lx[i]=parts(L[i],o[i]-D,edge)
 assert np.array_equal(X[:,:3],R[:,:3])
 pp={'base':q.copy()}
 for name,z in [('cross',X),('counts',X[:,:3]),('rotation',R),('lag',Lx)]:
  pp[name]=q.copy();pp[name][mon]=tr.fit(z,q,y,train,mon)
 return dict(pins=dict(block=PIN,h1=tr.SOURCE,reference=pin),day_train=int(train.sum()),day_monitor=int(mon.sum()),long_gap_seconds=edge/1000,
  monitor=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),full=summary(t,y,p,pp))
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True,allow_nan=False))
