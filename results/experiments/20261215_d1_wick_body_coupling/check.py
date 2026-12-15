from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def main():');b=s.index('    f=Path("daily39')
s=s[:a]+'''def align(B,W):
    a=B/np.maximum(np.mean(np.abs(B),axis=1,keepdims=True),1e-12)
    C=np.roll(W.reshape(len(W),2,12),6,axis=2).reshape(W.shape)
    def f(x,b):
        return ((x-x.mean(1,keepdims=True))*(b-b.mean(1,keepdims=True))).mean(1)
    def ff(x):
        return np.c_[f(x,a),f(x[:,12:],a[:,12:])]
    return ff(W),ff(C)
def main():
    demo=np.tile(np.r_[np.ones(6),-np.ones(6)],2)[None,:]
    u,v=align(demo,-demo)
    np.testing.assert_equal(u,-v)
    np.testing.assert_equal(u,[[-1,-1]])
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    a=np.log(A[:,24:,:4])
    b=a[:,:,3]-a[:,:,0]
    upper=a[:,:,1]-np.maximum(a[:,:,0],a[:,:,3])
    lower=np.minimum(a[:,:,0],a[:,:,3])-a[:,:,2]
    assert np.min(upper[ok])>=-1e-14 and np.min(lower[ok])>=-1e-14
    w=(lower-upper)/np.maximum(a[:,:,1]-a[:,:,2],1e-12)
    same,witness=align(b,w)
    f=np.c_[b.sum(1),np.abs(b).sum(1),a[:,:,1].max(1)-a[:,:,2].min(1),w.mean(1),np.abs(w).mean(1)]
    F=dict(common=f,paired=np.c_[f,same],rolled=np.c_[f,witness])
'''+s[b:]
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             altered_coupling=int(sum(np.any(abs(same[ev]-witness[ev])>1e-12,axis=1))),"+s[b:]
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rolled=ci(h,H['rolled']),ci_common=ci(h,H['common'])")
needle="w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,"""ft=f[train];z=(f-ft.mean(0))/np.maximum(ft.std(0),1e-12)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w""")
exec(compile(s,str(src),'exec'))
