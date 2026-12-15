import sys,json,hashlib,csv
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de'
pairs=[]
with f.open() as inp:
    rows=csv.DictReader(inp);assert rows.fieldnames==['observation_date','DCOILBRENTEU']
    for row in rows:
        day=np.datetime64(row['observation_date'],'D')
        assert day<np.datetime64('2022')
        p=row['DCOILBRENTEU']
        if p in ('','.'):continue
        val=float(p);assert val>0
        pairs.append((day,val))
T=np.array([d for d,_ in pairs]);assert np.all(np.diff(T)>np.timedelta64(0,'D'))
P=np.array([v for _,v in pairs])
R=np.diff(np.log(P))
def ribbon(w):
    a=np.cumsum(w)[:-1]-np.arange(1,len(w))*sum(w)/len(w)
    use=np.flatnonzero(abs(a)>1e-12)
    return [a.sum()/abs(a).sum(),np.sign(a[use[-1]])] if len(use) else [0,0]
def token(t,dates,ret,lag):
    cut=t-np.timedelta64(lag,'D')
    ix=np.searchsorted(dates,cut,side='right')-1
    if ix<10:return None
    assert dates[ix]<=cut<t
    r=ret[ix-10:ix];assert len(r)==10
    return np.r_[r[-1],sum(r[-3:]),sum(r),np.std(r),ribbon(r),ribbon(np.roll(r,3))]
t=T[100]
mut=R.copy();mut[T[1:]>t-np.timedelta64(7,'D')]=2000
np.testing.assert_equal(token(t,T,R,7),token(t,T,mut,7))
assert ribbon(np.arange(10))!=ribbon(np.roll(np.arange(10),3))
lags=(1,7,14)
X={k:[token(t,T,R,k) for t in T[:-1]] for k in lags}
ok=np.logical_and.reduce([[w is not None for w in X[k]] for k in lags])
y=R[ok]>0;o=T[:-1][ok];target=T[1:][ok]
tr=target<np.datetime64('2019');arms={}
for k in lags:
    Z=np.stack([x for i,x in enumerate(X[k]) if ok[i]])
    for n,cols in [('price',list(range(4))),('ribbon',list(range(6))),('rotated',[0,1,2,3,6,7])]:
        v=Z[:,cols];scale=StandardScaler().fit(v[tr])
        lm=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(scale.transform(v[tr]),y[tr])
        arms[k,n]=lm.predict_proba(scale.transform(v))[:,1]
out=dict(n_train=int(sum(tr)),n_prints=len(T),range=[str(T[0]),str(T[-1])],cohorts={})
for lo,hi in [('2019','2020'),('2020','2022')]:
    m=(o>=np.datetime64(lo))&(target<np.datetime64(hi))
    Y=y[m];g=np.unique(o[m].astype('datetime64[M]'),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    a={}
    for k in lags:
        ref=(arms[k,'price'][m]>.5)==Y
        a[k]={}
        for n in ('price','ribbon','rotated'):
            v=arms[k,n][m];hit=(v>.5)==Y;diff=hit.astype(int)-ref
            w=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
            a[k][n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(v-Y).mean()),
                         fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                         ci_pp=(100*np.quantile((w[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['cohorts'][lo]=dict(n=len(Y),arms=a)
print(json.dumps(out,indent=2))
