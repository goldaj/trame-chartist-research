import csv,sys,json,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D=86400
def read(path,sha,rf,df,k,fmt):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    d={}
    with path.open() as f:
        q=csv.DictReader(f);assert q.fieldnames==rf
        for row in q:
            day=int(np.datetime64(datetime.strptime(row[df],fmt).date(),'s').astype(int))
            assert day<1640995200 and day not in d
            if row[k] not in ('','N/A','NA','.'):d[day]=float(row[k])
    return d
p0,p1,p2=map(Path,sys.argv[1:4])
Q=read(p0,'9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c',['Date','5 YR','7 YR','10 YR','20 YR','30 YR'],'Date','10 YR','%m/%d/%y')
V=read(p1,'89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679',['date','close'],'date','close','%Y-%m-%d')
K=np.array(sorted(Q.keys()&V.keys()))
def token(o,K,Q,V):
    t=o-7*D;i=np.searchsorted(K,t,side='right')-1
    if i<10 or t-K[i]>4*D:return None
    d,k,l=K[i],K[i-5],K[i-10]
    assert d<=t<o
    return np.r_[(t-d)/D,Q[d],100*(Q[d]-Q[k]),np.log(V[d]),np.log(V[d]/V[k]),np.log(V[k]/V[l]),d]
oo=int(np.datetime64('2020-07-14','s').astype(int))
np.testing.assert_equal(token(oo,K,Q,V),token(oo,K,{**Q,oo:100.},{**V,oo:10000.}))
assert token(oo,K[K<oo-11*D],Q,V) is None
assert hashlib.sha256(p2.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(p2);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert max(t)<1640995200 and np.all(o%D==0)
Y0=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(u,K,Q,V) for u in o];ok=np.array([v is not None for v in F]);X=np.array([v if v is not None else np.zeros(7) for v in F])
tr=ok&(Y0>=2017)&(t<1546300800);assert tr.sum()>650
L=StandardScaler().fit(X[tr,:6]).transform(X[:,:6])
Z=np.c_[L,L[:,2]*L[:,4],L[:,2]*L[:,5]]
A={'TWIN':base}
for n,cols in [('age',[0]),('rate',[0,1,2]),('vix',[0,3,4]),('add',range(5)),('interact',[*range(5),6]),('lag',[*range(5),7])]:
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
        w=z[m];hit=(w>p[m])==Y;d=hit.astype(int)-B.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(d==1)),harm=int(sum(d==-1)),
        ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    O[yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),unique_common_dates=int(len(np.unique(X[m&ok,6]))),scores=R)
print(json.dumps(O,indent=2))
