import csv,sys,json,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D=86400
a,p0=map(Path,sys.argv[1:3])
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert sha(a)=='9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c'
d={}
with a.open() as f:
    q=csv.DictReader(f);assert q.fieldnames==['Date','5 YR','7 YR','10 YR','20 YR','30 YR']
    for row in q:
        day=int(np.datetime64(datetime.strptime(row['Date'],'%m/%d/%y').date(),'s').astype(int))
        assert day<1609459200
        z=[row[h] for h in ('5 YR','10 YR','30 YR')]
        if all(v not in ('','N/A','NA','.') for v in z):
            assert day not in d
            d[day]=np.rint(np.array(z,float)*100).astype(int)
K=np.array(sorted(d));P=np.array([d[k] for k in K])
def word(S):
    U=np.sign(np.diff(S,axis=0));V=U[[0,2,1,3]]
    counts=lambda u:np.hstack([(u==k).sum(0) for k in (-1,0,1)])
    switch=lambda u:(u[1:]!=u[:-1]).sum(0)
    assert np.array_equal(counts(U),counts(V)) and np.array_equal(U[[0,-1]],V[[0,-1]])
    return np.r_[S[-1],counts(U),U[0]*U[-1],switch(U),V[0]*V[-1],switch(V)]
assert not np.array_equal(word(np.cumsum([[0,0],[1,1],[1,1],[-1,-1],[-1,-1]],axis=0))[-8:-4],word(np.cumsum([[0,0],[1,1],[1,1],[-1,-1],[-1,-1]],axis=0))[-4:])
def token(o,K,P):
    t=o-7*D;i=np.searchsorted(K,t,side='right')-1
    if i<4 or t-K[i]>4*D:return None
    d=K[i];assert d<=t<o
    W=P[i-4:i+1]
    return np.r_[(t-d)/D,W[-1,1],W[-1,1]-W[0,1],word(np.diff(W,axis=1)),d]
o0=int(np.datetime64('2020-07-14','s').astype(int))
j=(K<o0);np.testing.assert_equal(token(o0,K[j],P[j]),token(o0,K,P))
assert sha(p0)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(p0);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert max(t)<1640995200 and np.all(o%D==0)
Y0=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(u,K,P) for u in o];ok=np.array([v is not None for v in F]);X=np.array([v if v is not None else np.zeros(20) for v in F])
tr=ok&(Y0>=2017)&(t<1546300800);assert tr.sum()>650
Z=StandardScaler().fit(X[tr,:19]).transform(X[:,:19])
A={'TWIN':base}
for n,cols in [('ten',range(3)),('bag',range(11)),('word',range(15)),('matched',[*range(11),*range(15,19)])]:
    z=Z[:,cols];f=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(z[tr],y[tr])
    q=base.copy();a0=f.predict_proba(z[ok])[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a0,1e-9,1-1e-9))-logit(y[tr].mean())))
    A[n]=q
O={'train':int(sum(tr))}
for yr in (2019,2020):
    m=Y0==yr;Y=y[m];B=(base[m]>p[m])==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for n,z in A.items():
        w=z[m];hit=(w>p[m])==Y;di=hit.astype(int)-B.astype(int)
        num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(di==1)),harm=int(sum(di==-1)),
        ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    W=X[m&ok];O[yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),unique_dates=int(len(np.unique(W[:,-1]))),tokens_changed=int(np.any(W[:,11:15]!=W[:,15:19],1).sum()),scores=R)
print(json.dumps(O,indent=2))
