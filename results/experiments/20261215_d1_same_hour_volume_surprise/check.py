from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def main():');b=s.index('    f=Path("daily39')
s=s[:a]+'''def tokens(v,w,B):
    a=np.log1p(v);p=np.log1p(w)
    def f(z):
        d=a-z;t=d*np.sign(B)
        return np.c_[d.mean(1),t.mean(1),d[:,12:].mean(1),t[:,12:].mean(1)]
    u,c=f(p),f(np.roll(p,12,axis=1))
    np.testing.assert_allclose(u[:,0],c[:,0],atol=1e-14)
    return u,c
def main():
    a=np.ones((1,24));a[0,2]=5
    b=np.zeros((1,24));b[0,2]=1
    x,y=tokens(a,a,b)
    np.testing.assert_array_equal(x,np.zeros((1,4)))
    assert y[0,1]>0 and y[0,0]==0
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    w=A[:,:24,4];v=A[:,24:,4]
    r=np.log(A[:,24:,3]/A[:,24:,0]);u,z=tokens(v,w,r)
    f=np.c_[np.log(A[:,-1,3]/A[:,24,0]),np.log(A[:,24:,1].max(1)/A[:,24:,2].min(1)),abs(r).sum(1),
           np.log((1+v.sum(1))/(1+w.sum(1)))]
    F=dict(common=f,same=np.c_[f,u],rolled=np.c_[f,z])
'''+s[b:]
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             different_phase=int(sum(np.any(abs(u[ev]-z[ev])>1e-12,axis=1))),"+s[b:]
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rolled=ci(h,H['rolled']),ci_common=ci(h,H['common'])")
needle="w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,"""ft=f[train];z0=(f-ft.mean(0))/np.maximum(ft.std(0),1e-12)
            np.testing.assert_allclose(z0[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z0,q,y,train,ev);P[name]=w""")
exec(compile(s,str(src),'exec'))
