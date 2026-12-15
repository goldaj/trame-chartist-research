from pathlib import Path
import csv,sys,json,hashlib
import numpy as np
from sklearn.linear_model import LogisticRegression
PINS=('30595baa57a05471f7e7597eb44c92ffa5084fe965fd9eddcf2c267bfe3a0559',
      '89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679',
      '54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32')
def read(p):
    with p.open() as f:return {r['date']:float(r['close']) for r in csv.DictReader(f)}

def main():
    files=list(map(Path,sys.argv[1:4]))
    assert tuple(hashlib.sha256(p.read_bytes()).hexdigest() for p in files)==PINS
    G=read(files[0]);V=read(files[1]);D=dict(json.loads(files[2].read_bytes()))
    assert len(G)==3092 and max(set(G)|set(V)|set(D))<'2022-01-01'
    assert all(v>0 for d in (G,V,D) for v in d.values())
    s=sorted(D);q=np.log([D[d] for d in s]);d=np.diff(q)
    def rv(i):
        assert i>=20
        return float(np.std(d[i-20:i])*np.sqrt(252)*100)
    def features(i,g,v):
        assert i>=24
        ds=[s[i-k] for k in (2,3,4)]
        if not all(j in g and j in v for j in ds):return None
        a=np.log([g[j] for j in ds]);b=np.log([v[j] for j in ds])
        r=np.log([max(rv(i-k),1e-6) for k in (2,3,4)])
        a0=a-r;b0=b-r
        base=[q[i]-q[i-1],q[i]-q[i-5],q[i]-q[i-20],rv(i)]
        age=[int((np.datetime64(s[i])-np.datetime64(s[i-2])).astype(int))]
        return np.r_[base,age,a[0],a[0]-a[1],a0[0],a0[0]-a0[1],b0[0],b0[0]-b0[1],a0[1],a0[1]-a0[2]]
    I=[];X=[]
    for i in range(24,len(s)-1):
        a=features(i,G,V)
        if a is not None:I.append(i);X.append(a)
    i=np.asarray(I);X=np.stack(X);tt=np.array([s[j+1] for j in i],dtype='datetime64[D]');Y=d[i]>0
    for j in range(0,len(tt),73):
        k=i[j];g={a:b for a,b in G.items() if a<=s[k-2]};v={a:b for a,b in V.items() if a<=s[k-2]}
        np.testing.assert_equal(features(k,g,v),X[j])
    base=X[:,:4];age=X[:,:5]
    F={'price':base,'age':age,'gvz':X[:,:7],'spread':np.c_[age,X[:,7:9]],
       'vix_witness':np.c_[age,X[:,9:11]],'delayed':np.c_[age,X[:,11:13]]}
    R={}
    for yr in (2020,2021):
        lo,hi=np.datetime64(str(yr)),np.datetime64(str(yr+1))
        m=(tt>=lo)&(tt<hi)
        first=np.searchsorted(np.array(s,dtype='datetime64[D]'),lo)
        T=(i+1)<first-20
        assert T.sum()>200 and not np.any(T&m)
        y=Y[m];P={}
        for name,f in F.items():
            a=f[T];u=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            P[name]=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(u[T],Y[T]).predict_proba(u[m])[:,1]
        Q={k:(p>.5)==y for k,p in P.items()}
        _,g=np.unique(tt[m].astype('datetime64[M]'),return_inverse=True)
        N=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Nj=N[J].sum(1)
        def ci(a,b):
            z=a.astype(int)-b.astype(int)
            S=np.c_[np.bincount(g,weights=z*y),np.bincount(g,weights=z*~y)]
            return np.quantile(100*(S[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
        s0={}
        for k,p in P.items():
            h=Q[k];b=Q['price']
            s0[k]=dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(p-y).mean()),
                repairs=int(sum(h&~b)),harms=int(sum(~h&b)),ci_base=ci(h,b),ci_vix=ci(h,Q['vix_witness']))
        R[str(yr)]=dict(n=int(sum(m)),train=int(sum(T)),ups=int(sum(y)),scores=s0)
    print(json.dumps(dict(pins=PINS,cboe_count=len(G),cboe_first=min(G),cboe_last=max(G),results=R),indent=2))
if __name__=="__main__":main()
