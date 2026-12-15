import csv,sys,json,hashlib
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=86400
def read(f,col,h):
    f=Path(f);assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    a={}
    with f.open() as inp:
        rr=csv.DictReader(inp);assert rr.fieldnames==['observation_date',col]
        for r in rr:
            k=int(np.datetime64(r['observation_date'],'s').astype(int));assert k<1640995200 and k not in a
            if r[col] not in ('','.','NA'):
                v=float(r[col]);assert v>0
                a[k]=v
    return a
sources=[
 ('SP500','6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450'),
 ('DCOILBRENTEU','c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de'),
 ('DEXUSEU','627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2')]
def word(a):
    s=np.sign(a);z=np.flatnonzero(s);return np.r_[s,(s[:-1]!=s[1:]).sum(),3-z[-1] if len(z) else 4]
def token(o,K,P):
    t=o-7*D;i=np.searchsorted(K,t,side='right')-1
    if i<12 or t-K[i]>4*D:return None
    d=K[i];assert d<=o-7*D<o
    r=np.diff(np.log(P[i-12:i+1]));u=np.clip(r/max(1e-8,np.median(np.abs(r))),-5,5)
    v=u[-4:]
    return np.r_[u[-1],sum(v),sum(abs(v)),sum(u),sum(abs(u)),word(v),word(np.roll(v,1))]
assert np.any(word(np.array([1.,1,-1,1]))!=word(np.array([1.,1,1,-1])))
datasets={}
for (n,h),f in zip(sources,sys.argv[1:4]):
    raw=read(f,n,h);K=np.array(sorted(raw));P=np.array([raw[k] for k in K])
    a=int(np.datetime64('2020-07-14','s').astype(int));m=K<a
    np.testing.assert_equal(token(a,K,P),token(a,K[m],P[m]))
    t=K[1:];o=K[:-1];y=np.diff(P)>0;F=[token(z,K,P) for z in o];ok=np.array([v is not None for v in F])
    tr=ok&(o>=1483228800)&(t<1577836800)
    X=np.array([v if v is not None else np.zeros(17) for v in F])
    datasets[n]=(tr,ok,t,o,y,X)
def fit(names,cols,X):
    xx=[];yy=[];ww=[]
    for n in names:
        tr,_,_,_,y,z=datasets[n]
        t=y[tr];assert t.sum()>200 and (~t).sum()>200
        weight=np.where(t,.5/sum(t),.5/sum(~t))
        xx.append(z[tr][:,cols]);yy.append(t);ww.append(weight)
    a=np.concatenate(xx);b=np.concatenate(yy);w=np.concatenate(ww)
    assert np.isclose(w.sum(),len(names))
    w*=len(w)/w.sum()
    sc=StandardScaler().fit(a,sample_weight=w)
    f=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(a),b,sample_weight=w)
    return f.predict_proba(sc.transform(X[:,cols]))[:,1]
O={}
for n,(tr,ok,t,o,y,X) in datasets.items():
    years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    A={}
    for s,names in [('own',[n]),('others',[k for k in datasets if k!=n]),('pooled',list(datasets))]:
        for k,cols in [('base',list(range(5))),('word',list(range(11))),('rotate',[*range(5),*range(11,17)])]:
            A[s+'_'+k]=fit(names,cols,X)
    O[n]={'train_own':int(sum(tr))}
    for yr in (2020,2021):
        m=(years==yr)&ok;Y=y[m];B0=(A['own_base'][m]>.5)==Y
        _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
        ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
        R={}
        for k,z in A.items():
            w=z[m];hit=(w>.5)==Y;di=hit.astype(int)-B0.astype(int)
            num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
            R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(di==1)),harm=int(sum(di==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
        O[n][yr]=dict(n=int(sum(m)),missing=int(sum((years==yr)&~ok)),scores=R)
print(json.dumps(O,indent=2))
