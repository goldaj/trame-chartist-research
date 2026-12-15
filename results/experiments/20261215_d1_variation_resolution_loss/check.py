from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def main():');b=s.index('    f=Path("daily39')
s=s[:a]+'''def measure(r):
    tot=abs(r).sum(1)
    def loss(a,k):
        return abs(a).sum(1)-abs(a.reshape(len(a),-1,k).sum(2)).sum(1)
    def halves(a):
        u,v=a[:,:12],a[:,12:]
        return np.c_[(loss(v,3)-loss(u,3)),(loss(v,6)-loss(u,6))]/np.maximum(tot[:,None],1e-12)
    z=r.reshape(len(r),8,3)[:,[0,1,2,4,3,5,6,7],:].reshape(r.shape)
    a=np.c_[loss(r,3),loss(r,6)]/np.maximum(tot[:,None],1e-12)
    assert np.min(a)>=-1e-12
    return a,halves(r),halves(z)
def main():
    a=np.zeros((1,24));a[0,:2]=[1,-1];b=np.roll(a,12,axis=1)
    c=np.cumsum(a,axis=1);d=np.cumsum(b,axis=1)
    assert c[0,-1]==d[0,-1] and np.ptp(c)==np.ptp(d)
    f,x,_=measure(a);g,y,_=measure(b)
    np.testing.assert_equal(f,g);np.testing.assert_equal(x,-y);assert x[0,0]!=0
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    C=np.log(A[:,23:,3]);r=np.diff(C,axis=1)
    daily,recency,witness=measure(r)
    f=np.c_[r.sum(1),abs(r).sum(1),np.ptp(C,axis=1),daily]
    F=dict(common=f,fixed=np.c_[f,recency],rolled=np.c_[f,witness])
'''+s[b:]
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             changed_recency=int(sum(np.any(abs(recency[ev]-witness[ev])>1e-12,axis=1))),"+s[b:]
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rolled=ci(h,H['rolled']),ci_common=ci(h,H['common'])")
needle="w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,"""ft=f[train];z=(f-ft.mean(0))/np.maximum(ft.std(0),1e-12)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w""")
exec(compile(s,str(src),'exec'))
