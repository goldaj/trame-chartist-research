import sys,json,hashlib,csv
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2'
pairs=[]
with f.open() as inp:
    rows=csv.DictReader(inp);assert rows.fieldnames==['observation_date','DEXUSEU']
    for row in rows:
        day=np.datetime64(row['observation_date'],'D')
        assert day<np.datetime64('2022')
        p=row['DEXUSEU']
        if p in ('','.'):continue
        val=float(p);assert val>0
        pairs.append((day,val))
T=np.array([d for d,_ in pairs]);assert np.all(np.diff(T)>np.timedelta64(0,'D'))
P=np.array([v for _,v in pairs])
u=Path(sys.argv[2])
assert hashlib.sha256(u.read_bytes()).hexdigest()=='af8f7ae3bd5ec671a85dc6700aca6c2e80a873934103a6caf8c83f8ee6bb6a5e'
USD={}
with u.open() as f:
    rr=csv.DictReader(f);assert rr.fieldnames==['observation_date','DTWEXBGS']
    for z in rr:
        d=np.datetime64(z['observation_date'],'D');assert d<np.datetime64('2022')
        if z['DTWEXBGS'] in ('','.'):continue
        USD[d]=float(z['DTWEXBGS']);assert USD[d]>0
R=np.diff(np.log(P));C=np.intersect1d(T,list(USD));B=np.array([P[np.searchsorted(T,d)] for d in C]);U=np.array([USD[d] for d in C]);D=np.timedelta64(1,'D')
def ret(x,i,k):return np.log(x[i]/x[i-k])
def token(t,dates,ret0,c,b,u):
    cut=t-14*D
    ix=np.searchsorted(dates,cut,side='right')-1
    j=np.searchsorted(c,cut,side='right')-1
    if ix<10 or j<8 or cut-c[j]>4*D:return None
    r=ret0[ix-10:ix];assert len(r)==10 and dates[ix]<=cut and c[j]<=cut
    x=[ret(u,j,k) for k in (1,3)]
    y=[ret(b,j,k) for k in (1,3)]
    z=[ret(u,j-5,k) for k in (1,3)]
    return np.r_[r[-1],sum(r[-3:]),sum(r),r.std(),x,y,z,[ret(b,j-5,k) for k in (1,3)]]
t=T[np.searchsorted(T,np.datetime64('2020-03-19'))]
U1=U.copy();U1[C>t-14*D]=9999.
np.testing.assert_equal(token(t,T,R,C,B,U),token(t,T,R,C,B,U1))
assert token(t,T,R,C[C<t-18*D],B,U) is None
F=[token(t,T,R,C,B,U) for t in T[:-1]]
ok=np.array([x is not None for x in F]);X=np.array([x for x in F if x is not None])
o=T[:-1][ok];target=T[1:][ok];y=R[ok]>0
tr=(o>=np.datetime64('2019'))&(target<np.datetime64('2020'))
arms={}
res=[];lag=[]
for j in range(2):
    A=np.c_[np.ones(len(X)),X[:,6+j]];L=np.c_[np.ones(len(X)),X[:,10+j]]
    v=np.linalg.lstsq(A[tr],X[tr,4+j],rcond=None)[0]
    z=X[:,4+j]-A@v
    assert np.max(np.abs(A[tr].T@z[tr]))<1e-10
    res.append(z);lag.append(X[:,8+j]-L@v)
X=np.c_[X,*res,*lag]
for n,k in [('eur',range(4)),('raw_dollar',range(6)),('residual',[0,1,2,3,12,13]),('lag',[0,1,2,3,14,15])]:
    v=X[:,k];scale=StandardScaler().fit(v[tr])
    lm=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(scale.transform(v[tr]),y[tr])
    arms[n]=lm.predict_proba(scale.transform(v))[:,1]

out=dict(n_train=int(sum(tr)),n_prints=len(T),common_prints=len(C),cohorts={})
for yr in ('2020','2021'):
    m=o.astype('datetime64[Y]')==np.datetime64(yr)
    Y=y[m];g=np.unique(o[m].astype('datetime64[M]'),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    a={}
    ref=(arms['eur'][m]>.5)==Y
    for n,p in arms.items():
        v=p[m];hit=(v>.5)==Y;diff=hit.astype(int)-ref
        w=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        a[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(v-Y).mean()),
                     fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                     ci_pp=(100*np.quantile((w[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['cohorts'][yr]=dict(n=len(Y),arms=a)
print(json.dumps(out,indent=2))

