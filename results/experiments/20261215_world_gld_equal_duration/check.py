from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
old=Path(sys.argv[2]).read_bytes()
assert sha256(old).hexdigest()=="805f451942dc38e580159853996da90791c661081f2d9dd09f2a08c2974b4e2d"
src=old.decode().split('\nout={}',1)[0].replace('6a36fe1257fe1ecc8c38c55a1bf871948206760c76d2f4ff6ab797406095a23f','5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1')
exec(compile(src,sys.argv[2],'exec'))
T0=(o>=np.datetime64('2005'))&(t<np.datetime64('2015'))
T1=(o>=np.datetime64('2015'))&(t<np.datetime64('2019'))
T2=(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))
assert (len(days),len(sessions),holidays,len(origin),sum(T0),sum(T1),sum(T2))==(4463,4309,154,4298,2515,1005,756)
def mods(tr):
    V=R[:,-8:]
    W=np.sign(V).astype(int)*(1+(abs(V)>np.median(abs(V[tr]))))
    Z=np.array([process(w)[0][0] for w in W.tolist()])
    return np.stack([fit(U,tr),fit(np.c_[U,Z],tr)])
ml,mr=mods(T0),mods(T1)
def ba(m,pv):
    c=(pv[m]>.5)==y[m]
    return np.mean([np.mean(c[y[m]==d]) for d in (False,True)])
orig=[.5180967695939416,.5110109475752151,.5147007955724663,.5152196471809063,.47131491821910365,.4676829569600237]
v=[ba(m,a) for m,z in ((T1,ml),(T2,ml),(T2,mr)) for a in z]
np.testing.assert_allclose(v,orig,rtol=0,atol=1e-8)
ids=np.flatnonzero(T0)
early=np.isin(np.arange(len(y)),ids[:1005]);late=np.isin(np.arange(len(y)),ids[-1005:])
assert not (early&late).any() and sum(early)==sum(late)==sum(T1)==1005
all_fit={k:mods(z) for k,z in [('early_short',early),('late_short',late)]}|{'long':ml,'recent_short':mr}
old_label=y.copy();y=np.where(T2,~y,y)
for k,z in [('early_short',early),('late_short',late),('long',T0),('recent_short',T1)]:
    np.testing.assert_array_equal(all_fit[k],mods(z))
y=old_label
Y=y[T2]
_,g=np.unique(M[T2],return_inverse=True)
D0=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
ix=np.random.default_rng(42).integers(len(D0),size=(4096,len(D0)))
ds=D0[ix].sum(1)
ids=(ds>0).all(1); ix=ix[ids];ds=ds[ids]
result=dict(n_test=int(sum(T2)),replay_max_delta=float(np.max(abs(np.array(v)-orig))),arms={})
for k,mask in [('early_short',early),('late_short',late),('long',T0),('recent_short',T1)]:
    Z=all_fit[k]
    item=dict(train=int(sum(mask)),start=str(o[mask][0]),last_target=str(t[mask][-1]))
    for j,key in enumerate(('base','strict')):
        pv=Z[j]; fresh=mr[j]
        d=((pv[T2]>.5)==Y).astype(int)-((fresh[T2]>.5)==Y).astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        item[key]=dict(ba=float(ba(T2,pv)),brier=float(np.square(pv[T2]-Y).mean()),
                       diff_ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    result['arms'][k]=item
print(json.dumps(result,indent=2))
