from pathlib import Path
from hashlib import sha256
import sys
pins=['fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609','3e438fb8222c464214ba62c4044ad8cd083ab7561c9937009d96a6dd3a75276d']
for k,sha in zip(sys.argv[3:5],pins):
    assert sha256(Path(k).read_bytes()).hexdigest()==sha
parent=Path(sys.argv[3]).read_text()
exec(compile(parent.split('\ndef sign(',1)[0],sys.argv[3],'exec'))
other=Path(sys.argv[4]).read_text()
exec(compile('def token(r):'+other.split('\ndef token(r):',1)[1].split('\nf0=',1)[0],sys.argv[4],'exec'))
exec(compile('def fit(A,B,weight):'+other.split('\ndef fit(A,B,weight):',1)[1].split('\nR={}',1)[0],sys.argv[4],'exec'))
from scipy.optimize import minimize
B0=load_bs(2020)|load_bs(2021)
B1,fingerprints,rejected=load_bn(2020)
assert sha256(pred.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
j=np.load(pred);t=j['t'];o=t-H;y=j['y'].astype(bool);p=j['prior'];base=j['cut']
assert len(t)==43800 and t.max()<END and np.all(o%H==0)
trial=next(k for k in o if feat(B0,k) is not None)
toy={q:B0[q] for q in range(trial-6*H,trial,H)}
np.testing.assert_equal(feat(B0,trial),feat({**toy,trial:(1e30,1e30)},trial))
fb=[feat(B0,k) for k in o]
ok=np.array([z is not None for z in fb])
X=np.array([z if z is not None else np.zeros(5) for z in fb])
tr=ok&(o>=1577836800)&(t<1609459200)&np.array([all(jj in B0 and jj in B1 for jj in (k,t[i])) for i,k in enumerate(o)])
ids=np.flatnonzero(tr)
assert len(ids)>8500
r0=np.array([np.log(B0[t[i]][1]/B0[o[i]][1]) for i in ids])
s0=np.array([B1[t[i]][1]>B1[o[i]][1] for i in ids])
V=y[ids]
np.testing.assert_equal(V,r0>0)
dis=V!=s0
M=o[ids].astype('datetime64[s]').astype('datetime64[M]')
small=np.zeros(len(ids),bool);rnd=small.copy()
rng=np.random.default_rng(20261215)
for q in np.unique(M):
    for k in (False,True):
        i=np.flatnonzero((M==q)&(V==k))
        n=int(sum(dis[i]))
        small[i[np.argsort(abs(r0[i]),kind='stable')[:n]]]=True
        rnd[rng.permutation(i)[:n]]=True
        assert sum(small[i])==sum(rnd[i])==n
R={}
for n,z in [('complete',np.zeros(len(ids),bool)),('agree',dis),('small',small),('random',rnd)]:
    A=ids[~z]
    f=fit(X[A],y[A],np.ones(len(A)))
    q=base.copy();q[ok]=expit(logit(q[ok])+.25*f[ok])
    R[n]=(q,int(sum(z)))
test=o>=1609459200
Y=y[test];P=p[test];B=base[test];h=(B>P)==Y
w=np.where(Y,.5/sum(Y),.5/sum(~Y))
_,g=np.unique((o[test]+3*86400)//604800,return_inverse=True)
sel=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[sel].sum(1)
O=dict(n=int(sum(test)),qualified=int(sum(test&ok)),train=len(ids),rejected_binance=rejected,disagree=int(sum(dis)),
   amp_median_disagree_bps=float(1e4*np.median(abs(r0[dis]))),binance_pins=fingerprints,cut=float(w@h),cut_brier=float(np.square(B-Y).mean()))
for n,(z,c) in R.items():
    q=z[test];hit=(q>P)==Y;d=hit.astype(int)-h.astype(int)
    num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[sel].sum(1)
    O[n]=dict(n_removed=c,ba=float(w@hit),brier=float(np.square(q-Y).mean()),fix=int(sum(d==1)),
              harm=int(sum(d==-1)),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
print(json.dumps(O,indent=2))
