from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,sys,json
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1]); pin=sha256(f.read_bytes()).hexdigest()
assert pin=='9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c'
d={}
with f.open() as z:
    rr=csv.DictReader(z)
    assert rr.fieldnames==['Date','5 YR','7 YR','10 YR','20 YR','30 YR']
    for row in rr:
        dt=datetime.strptime(row['Date'],'%m/%d/%y').date()
        assert 2010<=dt.year<=2020 and dt not in d
        a=[row[k] for k in ('5 YR','10 YR','30 YR')]
        d[dt]=tuple(float(x) if x not in ('','N/A') else np.nan for x in a)
days=np.array(sorted(d),'datetime64[D]');P=np.array([d[k] for k in sorted(d)])
targets=days[np.isfinite(P[:,1])];central=P[np.isfinite(P[:,1]),1]
ok=np.isfinite(P).all(1); obs=days[ok]; X=P[ok]
def factor(i,x):
    ten=x[:,1];s=np.column_stack([ten-x[:,0],x[:,2]-ten])
    t=[ten[i],ten[i]-ten[i-1],ten[i]-ten[i-4],ten[i]-ten[i-12]]
    now=[*s[i],*(s[i]-s[i-4])]
    def path(a):
        u=np.sign(np.diff(s[a-4:a+1],axis=0))
        return np.r_[s[a],u.sum(0),u[0],u[-1],(u[1:]!=u[:-1]).sum(0)]
    return np.r_[t,now,path(i),path(i-8)]
ix=np.searchsorted(obs,targets[:-1]-3,side='right')-1
m=(ix>=12)
t=targets[1:][m];o=targets[:-1][m];ix=ix[m]
v=np.diff(central)[m];y=v>0
assert np.all(obs[ix]<=o-3) and np.all(t>o)
z=np.stack([factor(i,X) for i in ix]);assert z.shape[1]==28
np.testing.assert_equal(factor(ix[-1],X),factor(ix[-1],X[:ix[-1]+1]))
tr=t<np.datetime64('2018');test=o>=np.datetime64('2018')
R={}
for name,cols in [('ten',range(4)),('curve',range(8)),('grammar',[*range(4),*range(8,18)]),('lag',[*range(4),*range(18,28)])]:
    a=z[:,cols]; sc=StandardScaler().fit(a[tr]); a=sc.transform(a)
    M=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(a[tr],y[tr])
    R[name]=M.predict_proba(a)[:,1]
def eval(m):
    Y=y[m];_u,g=np.unique(o[m].astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],1)
    ib=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ib].sum(1)
    hit0=(R['ten'][m]>.5)==Y
    out={}
    for k,W in R.items():
        w=W[m];hit=(w>.5)==Y;a=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=a*Y),np.bincount(g,weights=a*~Y)],1)
        out[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2), brier=float(np.square(w-Y).mean()), fix=int(sum(a==1)),harm=int(sum(a==-1)),
                ci_pp=(100*np.quantile((num[ib].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return dict(n=int(sum(m)),ties=int(sum(v[m]==0)),results=out)
yr=o.astype('datetime64[Y]').astype(int)+1970
print(json.dumps(dict(pin=pin,full_curves=int(sum(ok)),n_train=int(sum(tr)),results={k:eval(m) for k,m in [('ALL',test),*((str(i),yr==i) for i in range(2018,2021))]}),indent=2))
