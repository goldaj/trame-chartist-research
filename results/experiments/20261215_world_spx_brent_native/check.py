import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3d0598dfba87999297c4691ef84b8976f9fc1f2b159e4c9fabc33dd962002dbf'
prefix=raw.decode().split('\nf=Path(sys.argv[3])',1)[0]
exec(compile(prefix,str(src),'exec'))
d=np.array(sorted(S));px=np.array([S[i] for i in d])
t=d[1:];o=d[:-1];y=np.diff(px)>0
assert np.max(t)<1640995200 and np.all(t>o)
F=[]
for i,t0 in enumerate(o):
    a=token(t0,K,P)
    if a is None or i<5: F.append(None);continue
    r=np.diff(np.log(px[i-5:i])) 
    assert d[i-1]<t0
    F.append(np.r_[a[:-1],(t0-d[i-1])/D,r[-1],r.sum(),np.abs(r).sum()])
ok=np.array([x is not None for x in F]);X=np.array([v if v is not None else np.zeros(29) for v in F])
tr=ok&(t<1577836800);assert tr.sum()>680
A={}
for n,cols in [('recent',range(25,29)),('lagged_spx',[0,1,3,5]),('add',range(7)),('word',range(13)),('rotate',[*range(7),*range(13,19)]),('lag_b',[*range(7),*range(19,25)])]:
    Z=X[:,cols];sc=StandardScaler().fit(Z[tr]);Z=sc.transform(Z)
    f=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(Z[tr],y[tr])
    A[n]=f.predict_proba(Z)[:,1]
O={'train':int(sum(tr))}
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in (2020,2021):
    m=(years==yr)&ok;Y=y[m];B0=(A['lagged_spx'][m]>.5)==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    R={}
    for n,z in A.items():
        w=z[m];hit=(w>.5)==Y;di=hit.astype(int)-B0.astype(int)
        num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
        R[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(di==1)),harm=int(sum(di==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    O[yr]=dict(n=int(sum(m)),missing=int(sum((years==yr)&~ok)),ties=int(sum(np.diff(px)[m]==0)),scores=R)
print(json.dumps(O,indent=2))
