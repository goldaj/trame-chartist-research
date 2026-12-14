from datetime import datetime,timezone
from pathlib import Path
import math,hashlib,zipfile,io,csv,sys,json
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
def ep(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
END=ep('2022-01-01')
def load(root):
    D={}; rejected=0
    for y in range(2017,2022):
        for m in range(8 if y==2017 else 1,13):
            f=root/f'BTCUSDT-1h-{y}-{m:02}.zip'
            assert hashlib.sha256(f.read_bytes()).hexdigest()==Path(str(f)+'.CHECKSUM').read_text().split()[0]
            with zipfile.ZipFile(f) as z,io.TextIOWrapper(z.open(f.name.replace('.zip','.csv'))) as h:
                for q in csv.reader(h):
                    x=int(q[0]); t=x//1000+3600
                    if datetime.fromtimestamp(x/1000,timezone.utc).strftime('%Y-%m')!=f'{y}-{m:02}' or x%3600000:
                        rejected+=1; continue
                    if t>=END or int(q[6])!=x+3599999:continue
                    assert t not in D
                    D[t]=math.log(float(q[4]))
    return D,rejected
def features(s):
    r=np.diff(s); total=np.abs(r).sum()
    energy=r@r
    if not total or not energy:return None
    d=(np.diff(s[[0,6,11,17,22]]))/total
    asym=(r@np.abs(r))/energy
    return np.r_[d,asym,r[-1]/total],np.array([.5*np.log(energy),r.sum()/total])
def context(z,t):
    a=[z[t-i*86400][1] for i in range(31) if t-i*86400 in z]
    return np.mean(a,axis=0) if len(a)>=20 else None
def run(root,ref):
    a,b=features(np.arange(23,dtype=float))
    a1,b1=features(-np.arange(23,dtype=float))
    assert np.allclose(a,-a1) and np.isclose(b[0],b1[0]) and b[1]==-b1[1]==1
    dummy={i*86400:(a,b) for i in range(35)}
    c=context(dummy,30*86400)
    dummy[31*86400]=(a,b1)
    assert np.array_equal(context(dummy,30*86400),c)
    D,rejected=load(root);Z={}
    for u in sorted(D):
        if (u+3600)%86400 or not all(u-d*3600 in D for d in range(23)):continue
        z=features(np.array([D[u-k*3600] for k in range(22,-1,-1)]))
        if z is not None:Z[u+3600]=z
    M={t:(p,h) for t,(p,_) in Z.items() if (h:=context(Z,t)) is not None}
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(ref,allow_pickle=False) as g:
        tt=g['t'];assert len(tt)==1826 and tt.max()<END and np.all(tt%86400==0)
        t,i,_=np.intersect1d(tt-86400,np.array(sorted(M)),return_indices=True)
        assert np.all(tt[i]==t+86400)
        yy=g['y'].astype(bool); base=g['additive']>g['prior']
    Y=yy[i]; B=base[i]
    X=np.stack([M[k][0] for k in t]); C=np.stack([M[k][1] for k in t])
    eval_=t>=ep('2021-01-01')
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    masks=[]
    for y in (2018,2019,2020):
        k=np.flatnonzero((yr==y)&(tt[i]<t[eval_].min()))
        assert len(k)>=340,(y,len(k))
        masks.append(k[-340:])
    scaler=StandardScaler().fit(C[np.concatenate(masks)])
    cc=scaler.transform(C); cent=np.stack([cc[k].mean(0) for k in masks])
    dist=((cc[eval_,None,:]-cent[None,:,:])**2).sum(-1)
    select=2-np.argmin(dist[:,::-1],axis=1)
    P=[]
    for ix in masks:
        m=make_pipeline(StandardScaler(),LogisticRegression(C=1.,max_iter=1000,class_weight='balanced'))
        m.fit(X[ix],Y[ix]);P.append(m.predict_proba(X[eval_])[:,1])
    P=np.stack(P).T
    j=i[eval_]; Ye=Y[eval_];Be=B[eval_];ok=Be==Ye
    ww=.5/np.bincount(yy.astype(int))[yy.astype(int)]
    w=.5/np.bincount(Ye.astype(int))[Ye.astype(int)]
    g=np.unique(t[eval_].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Ye==v)) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(v):
        net=(v==Ye).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=net*(Ye==b)) for b in (False,True)])
        return dict(ba=float(w@ok+w@net),glo=float(ww@(base==yy)+ww[j]@net),repair=int((net>0).sum()),harm=int((net<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(rejected_clock_rows=rejected,n=len(j),rep=float(w@ok),selected=np.bincount(select,minlength=3).tolist(),
        switches=int((select[1:]!=select[:-1]).sum()),same_ba_ceiling=float(w@((P>.5)==Ye[:,None]).any(axis=1)),
        fits={str(y):assess(P[:,n]>.5) for n,y in enumerate((2018,2019,2020))},
        mean=assess(P.mean(1)>.5),routed=assess(P[np.arange(len(P)),select]>.5))
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
