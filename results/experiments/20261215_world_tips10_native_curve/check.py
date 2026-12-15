import sys,json,csv,hashlib
from pathlib import Path
from bisect import bisect_left
from datetime import date
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from datetime import datetime
x=Path(sys.argv[1]);sha='9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c'
assert hashlib.sha256(x.read_bytes()).hexdigest()==sha
p={}
with x.open() as f:
    q=csv.DictReader(f);assert q.fieldnames==['Date','5 YR','7 YR','10 YR','20 YR','30 YR']
    for z in q:
        d=datetime.strptime(z['Date'],'%m/%d/%y').date();assert 2010<=d.year<=2020 and d not in p
        w=[z[k] for k in ('5 YR','10 YR','30 YR')]
        if any(v in ('','N/A','NA') for v in w):continue
        p[d]=np.array([float(v)*100 for v in w])
price=sorted(p)
def feature(t,dates,P):
    i=bisect_left(dates,t)-1
    if i<20 or (t-dates[i]).days>4:return None
    assert dates[i]<t
    a=P[dates[i]];b=P[dates[i-1]];c=P[dates[i-5]];d=P[dates[i-20]];e=P[dates[i-10]]
    curve=lambda z:np.diff(z)
    return np.r_[a[1],(a-b)[1],(a-c)[1],(a-d)[1],a[[0,2]],(a-c)[[0,2]],curve(a),curve(a-c),curve(c),curve(c-e)]
t0=date(2020,3,19)
np.testing.assert_equal(feature(t0,price,p),feature(t0,price,{**p,t0:np.array([-900.,600.,500.])}))
assert feature(t0,[d for d in price if (t0-d).days>4],p) is None
T=[];XX=[];YY=[];targ=[]
for o,t in zip(price,price[1:]):
    k=feature(o,price,p)
    if k is None:continue
    T.append(np.datetime64(o));targ.append(np.datetime64(t));XX.append(k);YY.append(p[t][1]>p[o][1])
o=np.array(T);t=np.array(targ);y=np.array(YY);X=np.stack(XX);tr=t<np.datetime64('2019')
arms={}
for n,k in [('price',range(4)),('levels',range(8)),('curve',[*range(4),*range(8,12)]),('lag',[*range(4),*range(12,16)])]:
    Z=X[:,k];sc=StandardScaler().fit(Z[tr])
    model=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(Z[tr]),y[tr])
    arms[n]=model.predict_proba(sc.transform(Z))[:,1]
out=dict(n_train=int(sum(tr)),native_prints=len(price),source_pin=sha,parts={})
for yr in (2019,2020):
    m=o.astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];ref=(arms['price'][m]>.5)==Y
    _,g=np.unique(o[m].astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for n,z in arms.items():
        w=z[m];hit=(w>.5)==Y;diff=hit.astype(int)-ref.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['parts'][yr]=dict(n=len(Y),arms=R)
print(json.dumps(out,indent=2))

