from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
def file(i,h):
    s=Path(sys.argv[i]).read_bytes()
    assert sha1(f'blob {len(s)}\0'.encode()+s).hexdigest()==h
    return s.decode()
k=file(1,'d36379e4cc53c570f6e37dbd7f8d5658278af0d3')
b=file(2,'10c6180e85ec6d893f128f902da9568d4825835b')
e=file(3,'db398c6201313831583e1eb98004c5a69d975803')
A={}
hook='    print(json.dumps(out,indent=2))'
assert k.count(hook)==1
exec(k.replace(hook,"    DATA.update(t=t[mon],y=y[mon],votes={k:p[mon]>pr[mon] for k,(_,p) in HITS.items()})"),{'__name__':'__main__','DATA':A})
B={'__name__':'__lib__'}
exec(b,B)
c,f=B['read']('H1',Path('input'),3600)
use=c<B['END'];c,f=c[use],f[use]
assert sha256(c.astype('<i8').tobytes()+f.astype('<f8').tobytes()).hexdigest()==B['PIN']
orig=B['load_all']
def own(*args):
    t,h,y,q,p,test,ok,train,F,amp,ao=orig(*args)
    return t,h,y,q,p,test,ok,train&(t>=1546300800),F,amp,ao
B['load_all']=own
P={}
g={'__name__':'__lib__','DATA':P}
assert e.count('        R[name]=')==1
exec(e.replace('        R[name]=',"        DATA[name]=(t[test],y[test],q[test]>p[test],S['decaying'][0][test,2:].sum(1)>.5)\n"+'        R[name]='),g)
g['selftest']()
g['evaluate'](B,'H1',c,f)
t=A['t'];y=A['y'];ref=A['votes']['CUT']
for a,b,c,_ in P.values():
    np.testing.assert_array_equal(t,a);np.testing.assert_array_equal(y,b);np.testing.assert_array_equal(ref,c)
V=np.array(list(A['votes'].values()));Z=np.array([v[3] for v in P.values()])
S=np.vstack((V,Z));assert len(S)==7 and len(y)==17520
assert len({r.tobytes() for r in S})==7
assert all(r.any() and (~r).any() for r in S)
assert not any(np.all(a!=b) for i,a in enumerate(S) for b in S[i+1:])
native=(V==y).any(0);alt=(np.vstack((ref,Z))==y).any(0);both=native|alt
cons=(V==ref).all(0); flip=(Z!=ref).any(0)
assert np.all(~native<=cons)
w=np.where(y,50/y.sum(),50/(~y).sum());gain=float(w@(~native&alt))
m=t.astype('datetime64[s]').astype('datetime64[M]')
W=np.zeros(512);rng=np.random.default_rng(20261215)
for mm in np.unique(m):
 for r in (False,True):
  i=np.flatnonzero((m==mm)&(ref==r)&cons)
  if not len(i):continue
  sh=rng.integers(1,len(i),len(W)) if len(i)>1 else np.zeros(len(W),int)
  x=flip[i];q=(w*~native)[i]
  for j,d in enumerate(sh):W[j]+=np.roll(x,d)@q
assert np.ptp(W)>0
Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
maj=S.sum(0)>=4
def bf(h,i):
 q=y[i];h=h[i];return float(50*(h[q].mean()+h[~q].mean()))
out={}
for n,i in [('union',np.ones(len(t),bool))]+[(str(k),Y==k) for k in (2020,2021)]:
 out[n]=dict(n=int(i.sum()),cut=bf(ref==y,i),analog=bf(native,i),tokens=bf(alt,i),union=bf(both,i),
  majority=bf(maj==y,i),analog_new=int(sum(native&~alt&i)),tokens_new=int(sum(alt&~native&i)))
out['witness']=dict(additive_gain=gain,quantiles=np.quantile(W,[.025,.5,.975]).tolist(),ge=int(sum(W>=gain-1e-12)),
  member_unique={k:int(sum((S[i]==y)&~(np.delete(S,i,0)==y).any(0))) for i,k in enumerate(list(A['votes'])+list(P))})
print(json.dumps(out,indent=2))
