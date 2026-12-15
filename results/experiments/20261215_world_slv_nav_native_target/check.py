from pathlib import Path
import sys,hashlib,runpy,json
import numpy as np
from sklearn.linear_model import LogisticRegression
p,model,archive,cal=map(Path,sys.argv[1:5])
pins=['185047508ff8b65eb17ef926ffe28bd3d05bc742f1857fc6a4245f722ca49548','d2ed8d5a549d4e7b44c51cfb68470a1402864d46d25e53cc5e01edcc53003fe3',
' b1de4fd7d2b33847157352dac79442b964ef58fdf401436b0dc0da4de564bcc8'.strip(),'54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32']
assert [hashlib.sha256(z.read_bytes()).hexdigest() for z in (p,model,archive,cal)]==pins
read=runpy.run_path(str(p))['read'];token=runpy.run_path(str(model))['token']
S=read(archive);G=dict(json.loads(cal.read_bytes()))
D=sorted(set(S)&set(G));t=np.array(D,dtype='datetime64[D]');delta=np.diff(t).astype(int)
assert len(D)==3951 and t[-1]<np.datetime64('2022')
s0='\n'.join(f'{d},{S[d][0]:f},{S[d][1]}' for d in sorted(S))+'\n'
assert hashlib.sha256(s0.encode()).hexdigest()=="bc55772bb16d6c3c9cd17110cee34a004b721beccb3cd8d57119f81e6719f77e"
N={k:{d:i for i,d in enumerate(sorted(z))} for k,z in [('SLV',S),('GLD',G)]}
good=(delta<=5)
for k,n in N.items():good&=(np.diff([n[d] for d in D])==1)
i=np.arange(30,len(t)-1);i=i[np.all(good[i[:,None]-np.arange(30,-1,-1)],axis=1)]
tt=t[i+1];before=t[i-30]
R={}
for name,rows in [('SLV_NAV',[float(S[d][0]) for d in D]),('GLD_close',[G[d] for d in D])]:
    P0=np.log(rows);y=P0[i+1]>P0[i]
    X=np.stack([token(P0[j-30:j+1]) for j in i])
    for n in range(0,len(tt),73):
        j=i[n];trunc=P0[:j+1]
        np.testing.assert_equal(token(trunc[-31:]),X[n])
    F={'base':X[:,:5],'adaptive':X[:,:11],'grid':np.c_[X[:,:5],X[:,11:]]}
    Z={}
    for yr in (2020,2021):
        lo,hi=np.datetime64(str(yr)),np.datetime64(str(yr+1))
        first=int(np.searchsorted(t,lo));m=(tt>=lo)&(tt<hi);Y=y[m]
        _,g=np.unique(tt[m].astype('datetime64[M]'),return_inverse=True)
        N0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
        J=np.random.default_rng(20261215).integers(len(N0),size=(1200,len(N0)));Nj=N0[J].sum(1)
        def ci(a,b):
            d=a.astype(int)-b.astype(int)
            U0=np.c_[np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)]
            return np.quantile(100*(U0[J].sum(1)/Nj).mean(1),[.025,.975]).tolist()
        M={}
        for tag,start in [('long','2007'),('recent','2015')]:
            T=(i+1<first-20)&(before>=np.datetime64(start))
            assert T.sum()>200 and not np.any(T&m)
            P={'up':np.ones(sum(m))}
            for k,x in F.items():
                a=x[T];u=(x-a.mean(0))/np.maximum(a.std(0),1e-9)
                P[k]=LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(u[T],y[T]).predict_proba(u[m])[:,1]
            H={k:(p>.5)==Y for k,p in P.items()}
            M[tag]=(int(sum(T)),P,H)
        O={}
        for tag,(n,P,H) in M.items():
            w={}
            for k,p in P.items():
                h=H[k];b=H['base']
                w[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(p-Y).mean()),
                         repair=int(sum(h&~b)),harm=int(sum(~h&b)),ci_base=ci(h,b),ci_grid=ci(h,H['grid']),
                         ci_recent=ci(h,M['recent'][2][k]))
            O[tag]=dict(train=n,scores=w)
        Z[str(yr)]=dict(n=int(sum(m)),unchanged=int(sum(P0[i[m]+1]==P0[i[m]])),
             different_token=int(sum(np.any(abs(X[m,5:11]-X[m,11:17])>1e-12,axis=1))),folds=O)
    R[name]=Z
print(json.dumps(dict(pins=pins,common_days=len(D),usable_target_origins=len(i),results=R),indent=2))
