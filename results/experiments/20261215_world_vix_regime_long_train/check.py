from pathlib import Path
import runpy,sys,hashlib
import numpy as np
from sklearn.linear_model import LogisticRegression
import json
a,b,old,new=map(Path,sys.argv[1:5])
pins=['f1cb9cb9d14f328268c635152aa1dec2eedd4141581f488bee53db63e0df8971','d2ed8d5a549d4e7b44c51cfb68470a1402864d46d25e53cc5e01edcc53003fe3',
'c7d02fdaf32fb73b2cbab2c8e2cb21149cad49683d990fb1843f45091a3f8e91',
'89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (a,b,old,new)]==pins
read=runpy.run_path(str(a))['read'];token=runpy.run_path(str(b))['token']
P=read(old);F=read(new);D=P.keys()&F.keys()
assert len(D)==956 and all(P[d]==F[d] for d in D)
Q={d:v for d,v in P.items() if d<min(F)}|F
dates=sorted(Q);t=np.array(dates,dtype='datetime64[D]');L=np.log([float(Q[d]) for d in dates])
cut=np.datetime64('2014-10-06')
i=np.arange(30,len(t)-1);keep=(t[i+1]<cut)|(t[i-30]>=cut)
i=i[keep];first_obs=t[i-30];tt=t[i+1];y=L[i+1]>L[i]
X=np.stack([token(L[j-30:j+1]) for j in i]);Fv={'base':X[:,:5],'adaptive':X[:,:11],'grid':np.c_[X[:,:5],X[:,11:]]}
for j in range(0,len(tt),73):
    k=i[j];np.testing.assert_equal(token(L[:k+1][-31:]),X[j])
R={}
for yr in (2020,2021):
    lo,hi=np.datetime64(str(yr)),np.datetime64(str(yr+1))
    first=int(np.searchsorted(t,lo));m=(tt>=lo)&(tt<hi);Y=y[m]
    tr=(i+1)<first-20
    post=tr&(first_obs>=cut);past=tr&(tt<cut);n=min(post.sum(),past.sum())
    I=np.flatnonzero(post)[-n:];J=np.flatnonzero(past)[-n:];ix=np.arange(len(tt))
    T={'recent':tr&(first_obs>=np.datetime64('2015-01-02')),'post_equal':np.isin(ix,I),'old_equal':np.isin(ix,J),'mixed':tr}
    assert T['post_equal'].sum()==T['old_equal'].sum() and not np.any(tr&m)
    _,g=np.unique(tt[m].astype('datetime64[M]'),return_inverse=True)
    N0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
    J=np.random.default_rng(20261215).integers(len(N0),size=(1200,len(N0)));Nj=N0[J].sum(1)
    def ci(a,b):
        d=a.astype(int)-b.astype(int)
        U0=np.c_[np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)]
        return np.quantile(100*(U0[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
    Z={}
    for tag,Tm in T.items():
        P={'up':np.ones(sum(m))}
        for k,x in Fv.items():
            a=x[Tm];u=(x-a.mean(0))/np.maximum(a.std(0),1e-9)
            P[k]=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(u[Tm],y[Tm]).predict_proba(u[m])[:,1]
        H={k:(p>.5)==Y for k,p in P.items()};Z[tag]=(P,H)
    Out={}
    for tag,(P,H) in Z.items():
        w={}
        for k,p in P.items():
            h=H[k];b=H['base']
            w[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(p-Y).mean()),
                     repair=int(sum(h&~b)),harm=int(sum(~h&b)),ci_base=ci(h,b),ci_grid=ci(h,H['grid']),
                     ci_recent=ci(h,Z['recent'][1][k]),ci_post=ci(h,Z['post_equal'][1][k]))
        Out[tag]=dict(train=int(T[tag].sum()),scores=w)
    R[str(yr)]=dict(n=int(sum(m)),used_old=int(past.sum()),used_post=int(post.sum()),folds=Out)
print(json.dumps(dict(pins=pins,observations=len(t),crossing_removed=int(sum(~keep)),results=R),indent=2))
