from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=src.read_text()
a=s.index('def gather');b=s.index('    f=Path("daily39')
s=s[:a]+'''def gather(s,x,o):
    h=o[:,None]+tr.DAY*np.arange(-7,1)
    j=np.minimum(np.searchsorted(s,h),len(s)-1)
    return x[j],(s[j]==h).all(1)
def weekday(t):
    return (t//tr.DAY+3)%7
def age(t):
    return np.array([3,1,1,1,1,1,2])[weekday(t)]
def main():
    demo=np.arange(np.datetime64('2021-08-13'),np.datetime64('2021-08-18')).astype('datetime64[s]').astype(int)
    np.testing.assert_equal(age(demo),[1,1,2,3,1])
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    C=np.log(A[:,:,3]);r=np.diff(C,axis=1)
    f=np.c_[r[:,-1],r[:,-3:].sum(1),r.sum(1),abs(r).sum(1)]
    a0=age(anchor);a3=age(anchor-3*tr.DAY)
    q0=np.c_[f,a0]
    F=dict(btc=f,age=q0,weekday=np.c_[f,np.eye(7)[weekday(anchor),1:]],fixed=np.c_[q0,f[:,:2]*a0[:,None]],rolled=np.c_[q0,f[:,:2]*a3[:,None]])
'''+s[b:]
a=s.index('             crossed=int');b=s.index('scores=scr)',a)
s=s[:a]+"             nonweek_age=int(sum(a0[ev]>1)),"+s[b:]
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_rolled=ci(h,H['rolled']),ci_btc=ci(h,H['btc']),ci_age=ci(h,H['age'])")
needle="w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w"
assert s.count(needle)==1
s=s.replace(needle,"""ft=f[train];z=(f-ft.mean(0))/np.maximum(ft.std(0),1e-12)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-8)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w""")
exec(compile(s,str(src),'exec'))
