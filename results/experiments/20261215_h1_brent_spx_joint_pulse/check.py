import csv,sys,json,hashlib
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D=86400
def read(f,col,h):
    f=Path(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    v={}
    with f.open() as inp:
        rr=csv.DictReader(inp);assert rr.fieldnames==['observation_date',col]
        for r in rr:
            k=int(np.datetime64(r['observation_date'],'s').astype(int));assert k<1640995200 and k not in v
            if r[col] not in ('','.','NA'):v[k]=float(r[col])
    return v
S=read(sys.argv[1],'SP500','6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450')
B=read(sys.argv[2],'DCOILBRENTEU','c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de')
# An oil observation <=0 cannot define a log return; never impute it.
K=np.array(sorted(S.keys()&B.keys()))
P=np.array([[S[k],B[k]] for k in K])
def word(v,w,g):
    r=np.sign(v*w)
    return np.r_[r,(r[1:]!=r[:-1]).sum(),g[r>0].sum()/max(1,g.sum())]
def token(o,K,P):
    t=(o//D)*D-7*D;i=np.searchsorted(K,t,side='right')-1
    if i<8 or t-K[i]>4*D:return None
    d=K[i];assert d<=o-7*D
    z=P[i-8:i+1]
    if np.min(z)<=0:return None
    r=np.diff(np.log(z),axis=0)
    s,b=r[-4:].T
    g=np.diff(K[i-4:i+1])//D
    return np.r_[(t-d)/D,s[-1],b[-1],s.sum(),b.sum(),np.abs(s).sum(),np.abs(b).sum(),
                 word(s,b,g),word(s,np.roll(b,3),g),word(s,r[:4,1],g),d]
a=int(np.datetime64('2020-07-14','s').astype(int));m=K<a
np.testing.assert_equal(token(a,K,P),token(a,K[m],P[m]))
f=Path(sys.argv[3]);assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(f);t=j['t'];o=t-3600;y=j['y'].astype(bool);p=j['prior'];base=j['cut']
assert max(t)<1640995200 and np.all(o%3600==0)
Y0=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(u,K,P) for u in o];ok=np.array([v is not None for v in F]);X=np.array([v if v is not None else np.zeros(26) for v in F])
tr=ok&(Y0>=2017)&(t<1546300800);assert tr.sum()>16500
A={'CUT':base}
for n,cols in [('returns',range(7)),('word',range(13)),('matched',[*range(7),*range(13,19)]),('lag',[*range(7),*range(19,25)])]:
    Z=X[:,cols];sc=StandardScaler().fit(Z[tr]);Z=sc.transform(Z)
    f=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(Z[tr],y[tr])
    q=base.copy();a0=f.predict_proba(Z[ok])[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a0,1e-9,1-1e-9))-logit(y[tr].mean())))
    A[n]=q
O={'train':int(sum(tr))}
for yr in (2019,2020,2021):
    m=Y0==yr;Y=y[m];B0=(base[m]>p[m])==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    R={}
    for n,z in A.items():
        w=z[m];hit=(w>p[m])==Y;di=hit.astype(int)-B0.astype(int)
        num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(di==1)),harm=int(sum(di==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    O[yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),unique_common_dates=int(len(np.unique(X[m&ok,-1]))),scores=R)
print(json.dumps(O,indent=2))
