from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def gather');b=s.index('    f=Path("daily39')
s=s[:a]+'''from scipy.stats import rankdata
def gather(s,x,o):
    h=o[:,None]+tr.DAY*np.arange(-7,1)
    j=np.minimum(np.searchsorted(s,h),len(s)-1)
    return x[j],(s[j]==h).all(1)
def main():
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    C=np.log(A[:,:,3]);r=np.diff(C,axis=1)
    F=np.c_[r[:,-1],r[:,-3:].sum(1),r.sum(1),abs(r).sum(1)]
'''+s[b:]
needle="        for name,f in F.items():\n            w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,'''        arg=t[train]
        assert np.all(arg<lo-20*tr.DAY)
        j=np.searchsorted(s,arg);i=np.searchsorted(s,arg-tr.DAY)
        assert np.all(s[j]==arg) and np.all(s[i]==arg-tr.DAY)
        ar=np.log(x[j,3]/x[i,3]);Y=y[train]
        assert np.all((ar>0)==Y)
        L=np.ones(len(ar))
        for right in (False,True):
            K=Y==right
            L[K]=.5+(rankdata(np.abs(ar[K]))-.5)/sum(K)
            np.testing.assert_allclose(L[K].mean(),1,atol=1e-14)
        G=np.random.default_rng(20261215);P0=L.copy()
        m0=arg.astype('datetime64[s]').astype('datetime64[M]')
        for month in np.unique(m0):
            for right in (False,True):
                ii=np.flatnonzero((m0==month)&(Y==right))
                P0[ii]=G.permutation(L[ii])
        f=F[train];z=(F-f.mean(0))/np.maximum(f.std(0),1e-12)
        a=z[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0))
        v=(z[ev]-mu)/sd;u=(a-mu)/sd
        for name,wg in dict(uniform=np.ones(len(ar)),large=L,small=2-L,perm=P0).items():
            f=np.linalg.solve((u.T*wg)@u/wg.sum()+.1*np.eye(u.shape[1]),u.T@(wg*(Y-q[train]))/wg.sum())
            w=q.copy();w[ev]=np.clip(q[ev]+.5*(v@f),0,1);P[name]=w
            if name=='uniform':np.testing.assert_allclose(w[ev],tr.fit(z,q,y,train,ev),atol=1e-13)
''')
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_perm=ci(h,H['perm']),ci_uniform=ci(h,H['uniform'])")
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             weight_changed=int(sum(L!=P0)),min_weight=float(L.min()),max_weight=float(L.max()),"+s[b:]
exec(compile(s,str(src),'exec'))
