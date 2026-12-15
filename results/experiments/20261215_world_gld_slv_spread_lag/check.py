from pathlib import Path
import sys,hashlib,runpy,json
import numpy as np
from sklearn.linear_model import LogisticRegression

read,archive,cal=map(Path,sys.argv[1:4])
pins=('185047508ff8b65eb17ef926ffe28bd3d05bc742f1857fc6a4245f722ca49548','b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8','54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32')
assert tuple(hashlib.sha256(z.read_bytes()).hexdigest() for z in (read,archive,cal))==pins
S=runpy.run_path(str(read))['read'](archive);G=dict(json.loads(cal.read_bytes()))
D=sorted(set(S)&set(G));t=np.array(D,dtype='datetime64[D]');delta=np.diff(t).astype(int)
assert len(D)==3951 and t[-1]<np.datetime64('2022')
s0='\n'.join(f'{d},{S[d][0]:f},{S[d][1]}' for d in sorted(S))+'\n'
assert hashlib.sha256(s0.encode()).hexdigest()=="bc55772bb16d6c3c9cd17110cee34a004b721beccb3cd8d57119f81e6719f77e"
N={k:{d:i for i,d in enumerate(sorted(z))} for k,z in [('SLV',S),('GLD',G)]}
good=(delta<=5)
for k,n in N.items():good&=(np.diff([n[d] for d in D])==1)
i=np.arange(26,len(t)-1);i=i[np.all(good[i[:,None]-np.arange(26,-1,-1)],axis=1)]
Y=np.log(np.asarray([G[d] for d in D],float));X=np.log(np.asarray([float(S[d][0]) for d in D]));A=Y-X
def feat(z,j,variance=False):
    v=np.diff(z[j[:,None]-np.arange(20,-1,-1)],axis=1)
    return np.c_[z[j]-z[j-1],z[j]-z[j-5],z[j]-z[j-20],v.var(1) if variance else v.std(1)]
f=feat(Y,i);g=feat(X,i-1);h=feat(A,i-1,True);j=feat(A,i-6,True)
for k in range(0,len(i),43):
    p=i[k]
    assert t[p-6]<t[p-1]<t[p]<t[p+1]
    np.testing.assert_equal(feat(A[:p],np.array([p-1]),True)[0],h[k])
    np.testing.assert_equal(feat(A[:p-5],np.array([p-6]),True)[0],j[k])
F=dict(base=f,silver=np.c_[f,g],spread=np.c_[f,h],lag5=np.c_[f,j])
y=Y[i+1]>Y[i];out={}
for yr in (2020,2021):
    a,b=np.datetime64(str(yr)),np.datetime64(str(yr+1))
    first=int(np.searchsorted(t,a));T=i+1<first-20;m=(t[i+1]>=a)&(t[i+1]<b)
    assert not np.any(T&m)
    P={}
    for k,v in F.items():
        z=(v-v[T].mean(0))/np.maximum(v[T].std(0),1e-12)
        P[k]=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(z[T],y[T]).predict_proba(z[m])[:,1]
    q=y[m];B=(P['base']>.5)==q
    _,u=np.unique(t[i[m]+1].astype('datetime64[M]'),return_inverse=True)
    N0=np.c_[np.bincount(u,weights=q),np.bincount(u,weights=~q)]
    J=np.random.default_rng(20261215).integers(len(N0),size=(1200,len(N0)));Nj=N0[J].sum(1)
    def ci(a,b):
        d=a.astype(int)-b.astype(int)
        W=np.c_[np.bincount(u,weights=q*d),np.bincount(u,weights=~q*d)]
        return np.quantile(100*(W[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
    out[yr]=dict(n=int(sum(m)),train=int(sum(T)),scores={k:dict(ba=float((H[q].mean()+H[~q].mean())/2),
             brier=float(np.square(v-q).mean()),repaired=int(sum(H&~B)),harmed=int(sum(~H&B)),ci_base=ci(H,B),ci_delay=ci(H,(P['lag5']>.5)==q))
             for k,v in P.items() for H in [(v>.5)==q]})
print(json.dumps(dict(pins=pins,overlap=len(D),n_matched=len(i),results=out),indent=2))
