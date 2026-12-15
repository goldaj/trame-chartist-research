from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="6276de322693ef1f062223f054705ef17f0a4af87f60c879d91b6f0aa8b59a67"
s=src.read_text().replace('range(24,len(s)-1)','range(25,len(s)-5,5)')
s=s.replace("tt=np.array([s[j+1] for j in i],dtype='datetime64[D]');Y=d[i]>0","""tt=np.array([s[j] for j in i],dtype='datetime64[D]')
    last=np.array([s[j+5] for j in i],dtype='datetime64[D]')
    assert np.all(np.diff(i)>=5)
    Y=np.abs(d[i[:,None]+np.arange(5)]).mean(1)*100""")
s=s.replace("'gvz':X[:,:7],","")
a=s.index('        m=(tt>=lo)')
b=s.index('    print(json.dumps',a)
s=s[:a]+'''        from scipy.stats import spearmanr
        from sklearn.linear_model import Ridge
        m=(tt>=lo)&(last<hi)
        first=np.searchsorted(np.array(s,dtype='datetime64[D]'),lo)
        T=(i+5)<first-20
        assert T.sum()>200 and not np.any(T&m)
        y=Y[m];P={'mean_train':np.full(m.sum(),Y[T].mean())}
        for name,f in F.items():
            a=f[T];u=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            P[name]=np.maximum(0,Ridge(alpha=2).fit(u[T],Y[T]).predict(u[m]))
        _,g=np.unique(tt[m].astype('datetime64[M]'),return_inverse=True)
        N=np.bincount(g)
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Nj=N[J].sum(1)
        def ci(v,b):
            S=np.bincount(g,weights=np.abs(v-y)-np.abs(b-y))
            return np.quantile(S[J].sum(1)/Nj,[.025,.975]).tolist()
        s0={}
        for k,p in P.items():
            s0[k]=dict(mae_pp=float(np.abs(p-y).mean()),rho=float(spearmanr(p,y).statistic) if k!='mean_train' else None,
                       ci_base=ci(p,P['price']),ci_vix=ci(p,P['vix_witness']))
        R[str(yr)]=dict(n=int(sum(m)),train=int(sum(T)),mean_target=float(y.mean()),scores=s0)
'''+s[b:]
exec(compile(s,str(src),'exec'))
