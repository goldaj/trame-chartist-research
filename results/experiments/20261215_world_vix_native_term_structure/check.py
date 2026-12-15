import sys,json,csv,hashlib
from pathlib import Path
from bisect import bisect_left
from datetime import date
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
F=[('observation_date','SP500','6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450'),('date','close','89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679'),('date','close','fd702d6da77b84d564b2ebd49e9b436b01980800c4663e188fbdff1069dd5853')]
def read(path,dk,vk,sha):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    d={}
    with path.open() as inp:
        rr=csv.DictReader(inp);assert rr.fieldnames==[dk,vk]
        for r in rr:
            k=date.fromisoformat(r[dk]);assert k.year<2022
            v=r[vk]
            if v in ('','.'):continue
            assert k not in d and float(v)>0
            d[k]=float(v)
    return d
p,v,w=[read(Path(f),*r) for f,r in zip(sys.argv[1:4],F)]
p,v=v,p
price=sorted(p);vol=sorted(p.keys()&w.keys());stocks=sorted(v)
def feature(t,price,vol,p,v,w):
    i=bisect_left(price,t)-1;j=bisect_left(vol,t)-1;k=bisect_left(stocks,t)-1
    if i<10 or j<5 or k<3 or (t-vol[j]).days>4 or (t-stocks[k]).days>4:return None
    assert price[i]<t and vol[j]<t and stocks[k]<t
    kv=vol[j];kl=vol[j-5]
    rr=np.diff(np.log([p[k] for k in price[i-10:i+1]]))
    V,W=np.log(p[kv]),np.log(w[kv])
    s=np.log(v[stocks[k]]/v[stocks[k-3]]);a=V-W;b=np.log(p[kl]/w[kl])
    return np.r_[rr[-1],rr[-3:].sum(),rr.sum(),rr.std(),V,W,s,a,a*s,b,b*s]

t0=date(2021,9,16)
np.testing.assert_equal(feature(t0,price,vol,p,v,w),feature(t0,price,vol,{**p,t0:9999},{**v,t0:9999},w))
assert feature(t0,price,[k for k in vol if (t0-k).days>4],p,v,w) is None
T=[];XX=[];YY=[];targ=[]
for o,t in zip(price,price[1:]):
    k=feature(o,price,vol,p,v,w)
    if k is None:continue
    T.append(np.datetime64(o));targ.append(np.datetime64(t));XX.append(k);YY.append(p[t]>p[o])
o=np.array(T);t=np.array(targ);y=np.array(YY);X=np.stack(XX);tr=t<np.datetime64('2020')
arms={}
for n,k in [('price',range(4)),('levels',range(6)),('stocks',[0,1,2,3,6]),('slope_with_context',[0,1,2,3,6,7,8]),('lag',[0,1,2,3,6,9,10])]:
    Z=X[:,k];sc=StandardScaler().fit(Z[tr])
    model=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(Z[tr]),y[tr])
    arms[n]=model.predict_proba(sc.transform(Z))[:,1]
out=dict(n_train=int(sum(tr)),native_prints=len(price),common_vol_prints=len(vol),source_pins=F,parts={})
for yr in (2020,2021):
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

