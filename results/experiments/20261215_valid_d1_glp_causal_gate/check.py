from pathlib import Path
import hashlib,sys,runpy,contextlib,io,json
import numpy as np
from scipy.stats import hypergeom
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1]);pin="8c9848648313fab329f8424d6c7db57c8968d5d8753a2e2b95a65d2c59fa7a51"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
old=sys.argv
try:
    sys.argv=[str(f),*old[2:]]
    with contextlib.redirect_stdout(io.StringIO()): G=runpy.run_path(str(f))
finally:sys.argv=old
t,y,p,q,X,Y=[G[k] for k in ('t','y','p','q','X','Y')]
P=G['P']['premium'];b=q>p;K=b==y;N=(P>p)!=b
assert len(t)==1826 and t.max()<1640995200 and np.isclose(G["scores"]["premium"]["ba"],.5285156075586271)
A=np.c_[b,q-p,P-p];C=X[:,:5];fold={}
vote={}
for name,F in [('margin',A),('market',C),('fused',np.c_[A,C])]:
    go=np.zeros(len(y),bool);fold[name]={}
    for yr in (2019,2020,2021):
        m=(Y==yr)&N;tr=(t<int(np.datetime64(str(yr),'s').astype(int))-20*86400)&N
        info=dict(train=int(sum(tr)),disagreements=int(sum(m)))
        if np.any(m) and sum(tr)>=40 and len(set(K[tr]))==2:
            mu=F[tr].mean(0);sd=F[tr].std(0);sd=np.where(sd>0,sd,1.)
            model=LogisticRegression(C=1,solver='lbfgs',max_iter=1000).fit((F[tr]-mu)/sd,~K[tr])
            quant=np.quantile(model.predict_proba((F[tr]-mu)/sd)[:,1],.75)
            go[m]=model.predict_proba((F[m]-mu)/sd)[:,1]>quant
        info['switch']=int(sum(go&m));fold[name][str(yr)]=info
    vote[name]=go
mo=t.astype('datetime64[s]').astype('datetime64[M]')
def metrics(m,s):
    repair=m&s&~K;harm=m&s&K
    z=K^s;nc=[int(sum(m&~y)),int(sum(m&y))]
    ba=lambda v:float((v[m&y].mean()+v[m&~y].mean())/2)
    H=[np.array([1.]),np.array([1.])]
    rs=repair.astype(int)-harm.astype(int)
    obs=int(sum(rs[m&~y]))*nc[1]+int(sum(rs[m&y]))*nc[0]
    offset=[0,0]
    for month in np.unique(mo[m]):
        for side in (False,True):
            b0=m&N&(mo==month)&(b==side);n=int(sum(b0))
            if not n:continue
            k=int(sum(b0&s));g=int(sum(b0&~K));a=max(0,k+g-n);v=min(k,g)
            q=np.zeros(v+1);q[a:]=hypergeom.pmf(np.arange(a,v+1),n,g,k)
            j=int(not side);H[j]=np.convolve(H[j],q);offset[int(side)]+=k
    # Each repair contributes both +w(actual) and removes the harm -w(CUT-side) in expectation.
    W=(np.arange(len(H[0]))[:,None]+np.arange(len(H[1]))[None,:])*(nc[0]+nc[1])-offset[0]*nc[1]-offset[1]*nc[0]
    return dict(n=int(sum(m)),switch=int(sum(m&s)),repairs=int(sum(repair)),harms=int(sum(harm)),
                ba=ba(z),twin=ba(K),exact_null=float(np.clip(np.sum((H[0][:,None]*H[1][None,:])[W>=obs]),0,1)))
assert metrics(Y>=2019,np.zeros(len(y),dtype=bool))['exact_null']==1
print(json.dumps(dict(folds=fold,results={label:{k:metrics(m,s) for k,s in vote.items()} for label,m in [('2019_21',Y>=2019),*[(str(j),Y==j) for j in (2019,2020,2021)]]}),indent=2))
