"""check.py ROOT TWIN PINNED_H1_READER; output aggregated research metrics."""
from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[3]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=24*H
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
perm=np.random.default_rng(20261215).permutation(16)
def norm(z):
    den=np.abs(z).sum()
    return z.sum()/den if den else 0
def detail(r):
    return [norm(np.diff(r.reshape(-1,2,k//2).sum(2),axis=1).ravel()) for k in (2,4,8,16)]
def encode(r):
    r4=r.reshape(4,4)
    return np.r_[r4.sum(1),np.abs(r4).sum(1),detail(r),detail(r[perm]),[norm(v**3) for v in r4]]
assert detail(np.tile([1,-1,1,-1],4))!=detail(np.tile([-1,1,-1,1],4))
np.testing.assert_equal(encode(np.tile([1,-1],8))[:8],encode(np.tile([-1,1],8))[:8])
def feat(o,B):
    a=range(o-16*H,o,H)
    if not all(t in B for t in a): return None
    return encode(np.array([np.log(B[t][1]/B[t][0]) for t in a]))
fx={i*H:(1,1+i/100,2,.5) for i in range(1,17)}
o0=17*H
np.testing.assert_equal(feat(o0,fx),feat(o0,{**fx,o0:(1,20,20,.5)}))
assert feat(o0,{k:v for k,v in fx.items() if k!=5*H}) is None
B={}
for yr in range(2017,2022):B.update(load_bs(yr))
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(o)==1826 and max(t)<END and np.all(o%D==0) and np.all(np.diff(o)>0)
F=[feat(k,B) for k in o];ok=np.array([v is not None for v in F]);tr=ok&(t<1577836800)
X=np.asarray([v if v is not None else np.zeros(20) for v in F])
arms={'TWIN':base}
for k,i in [('base',[]),('details',range(8,12)),('permutation',range(12,16)),('asymmetry',range(16,20))]:
    Z=X[:,[*range(8),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'seed':20261215,'source_sha256':PINS,'years':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;d=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),scores=R)
print(json.dumps(out,indent=2))
