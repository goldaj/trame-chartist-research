from pathlib import Path
import sys
src=Path(sys.argv[4]).read_text()
assert '\nassert hashlib.sha256(pred.read_bytes())' in src
exec(compile(src.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
B={}
for yr in range(2017,2022):B.update(load_bs(yr))
def features(o,b):
    tt=[o-H-k*H for k in range(23,-1,-1)]
    if not all(j in b for j in tt):return None
    assert tt[-1]==o-H
    r=np.asarray([np.log(b[j][1]/b[j][0]) for j in tt]).reshape(4,6)
    return np.r_[r.sum(1),abs(r).sum(1)]
def cross(ret):
    i=np.flatnonzero(abs(ret)>.01)
    return int(np.sign(ret[i[0]])) if len(i) else 0
assert cross(np.array([.008,-.02,.04]))==-1
assert cross(np.array([.009,.01,-.01]))==0
def label(o,b):
    tt=[o+k*H for k in range(25)]
    if not all(u in b for u in tt):return None
    f=np.log([b[u][1] for u in tt])
    r=f[1:]-f[0]
    return cross(r),r[-1]>0
o0=1577836800
j0=features(o0,B)
assert j0 is not None
D0={i:s for i,s in B.items() if o0-24*H<=i<=o0-H}
D0[o0]=(1e-8,1e15,1e15,1e-8)
np.testing.assert_array_equal(features(o0,D0),j0)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
F=[features(o0,B) for o0 in o];L=[label(o0,B) for o0 in o]
ok=np.array([v is not None and w is not None for v,w in zip(F,L)])
assert all(y[i]==L[i][1] for i in np.flatnonzero(ok))
X=np.asarray([v if v is not None else np.zeros(8) for v in F])
C=np.asarray([v[0] if v is not None else 0 for v in L])
tr=ok&(t<1577836800)
assert sum(tr)>900
C0=C[tr].copy();Y=y[tr]
M=o[tr].astype('datetime64[s]').astype('datetime64[M]')
perm=np.random.default_rng(20261215)
for q in np.unique(M):
    for w in (False,True):
        i=np.flatnonzero((M==q)&(Y==w))
        C0[i]=perm.permutation(C0[i])
def fit(Z):return LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(S[tr],Z)
def bridge(C):
    return np.asarray([(1+sum(Y&(C==k)))/(2+sum(C==k)) for k in (-1,0,1)])
sc=StandardScaler().fit(X[tr]); S=sc.transform(X)
models={k:fit(v) for k,v in [('binary',Y),('via',C[tr]),('shuffled',C0)]}
Br=bridge(C[tr]);np.testing.assert_array_equal(Br,bridge(C0))
freq=np.mean(Y)
q0=base.copy()
arms={'TWIN':base}
for k,mo in models.items():
    pp=mo.predict_proba(S[ok]);q=base.copy()
    if k=='binary':
        assert np.array_equal(mo.classes_,[False,True]);prob=pp[:,1]
    else:
        assert np.array_equal(mo.classes_,[-1,0,1]);prob=pp@Br
    q[ok]=expit(logit(np.clip(base[ok],1e-9,1-1e-9))+.25*(logit(np.clip(prob,1e-9,1-1e-9))-logit(freq)))
    arms[k]=q
def compare(m):
    Y=y[m];q=base[m];P=p[m]
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    base_hit=(q>P)==Y
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>P)==Y
        d=hit.astype(int)-base_hit.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),
                  fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return R
out=dict(train=int(sum(tr)),train_counts=[int(sum(tr&(C==k))) for k in (-1,0,1)],up_by_class=Br.tolist(),years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    lp={k:float(log_loss(C[m&ok],models[k].predict_proba(S[m&ok]),labels=[-1,0,1])) for k in ('via','shuffled')}
    freqC=np.array(out['train_counts'])/sum(tr)
    lp['constant']=float(log_loss(C[m&ok],np.tile(freqC,(sum(m&ok),1)),labels=[-1,0,1]))
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),counts=[int(sum(m&ok&(C==k))) for k in (-1,0,1)],scores=compare(m),aux_log_loss=lp)
print(json.dumps(out,indent=2))
