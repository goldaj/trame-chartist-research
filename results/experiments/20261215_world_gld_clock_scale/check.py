from pathlib import Path
import sys
import hashlib
import numpy as np
def encode(r,g,power):
    assert len(r)==len(g)==10 and np.all(g>0)
    x=r/(g**power)
    return [x[-1],sum(x[-3:]),sum(x),np.std(x)]
def token(i,r,g,shift,power):
    keys=np.arange(i-10,i)
    assert max(keys)<i
    return encode(r[keys],g[keys-shift],power)
fx=np.ones(16)
gx=np.array([1]*14+[3,5])
assert token(15,fx,gx,0,.5)[0]<token(15,fx,gx,3,.5)[0]
mut=fx.copy();mut[15]=-100
assert token(15,fx,gx,0,1)==token(15,mut,gx,0,1)
if len(sys.argv)==2 and sys.argv[1]=='--fixtures':
    print('fixtures ok')
    raise SystemExit
old=Path(sys.argv[2]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(old).hexdigest()=='805f451942dc38e580159853996da90791c661081f2d9dd09f2a08c2974b4e2d'
src=old.decode().split('\nout={}',1)[0].replace('6a36fe1257fe1ecc8c38c55a1bf871948206760c76d2f4ff6ab797406095a23f','5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1')
exec(compile(src,sys.argv[2],'exec'))
gap=np.diff(dates).astype(int)
good=origin>=13
F={k:np.asarray([token(i,r,gap,shift,pow_) if i>=13 else [0]*4 for i in origin]) for k,(shift,pow_) in
    {'base':(0,0),'sqrt':(0,.5),'linear':(0,1),'witness_lag3':(3,.5)}.items()}
np.testing.assert_allclose(F['base'][good],U[good],rtol=0,atol=1e-12)
T0=good&(o>=np.datetime64('2005'))&(t<np.datetime64('2015'))
assert sum(T0)==2515
P={k:fit(v,T0) for k,v in F.items()}
def stats(mask):
 Y=y[mask]
 if len(np.unique(Y))<2:return None
 B=P['base'][mask]>.5
 _,g=np.unique(M[mask],return_inverse=True)
 d=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
 ix=np.random.default_rng(42).integers(len(d),size=(4096,len(d)));ds=d[ix].sum(1)
 ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
 ret={}
 for k,p in P.items():
    x=p[mask];ok=(x>.5)==Y;diff=ok.astype(int)-(B==Y)
    n=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
    ret[k]=dict(ba=float((ok[Y].mean()+ok[~Y].mean())/2),brier=float(np.square(x-Y).mean()),
       fixes=int(sum(diff==1)),harms=int(sum(diff==-1)),delta_ci_pp=(100*np.quantile((n[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
 return dict(n=len(Y),arms=ret)
ret={'train':int(sum(T0)),'parts':{}}
for a,b,expected in [('2015','2019',.5180967695939416),('2019','2022',.5147007955724663)]:
 mask=good&(o>=np.datetime64(a))&(t<np.datetime64(b))
 val=stats(mask)
 np.testing.assert_allclose(val['arms']['base']['ba'],expected,rtol=0,atol=1e-8)
 ret['parts'][a]=dict(full=val,after_gap=stats(mask&(gap[origin-1]>1)),after_single_day=stats(mask&(gap[origin-1]==1)))
print(json.dumps(ret,indent=2))
