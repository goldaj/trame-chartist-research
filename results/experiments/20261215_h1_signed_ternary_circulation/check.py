from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def rotate(z,k):
    d=(z[:,k:]-z[:,:-k])%3
    return (d==1).mean(1)-(d==2).mean(1),(d!=0).mean(1)
def grams(a):
    r=np.diff(a,axis=1)
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(r).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    e=.25*np.abs(r).mean(1,keepdims=True)
    z=(r>e).astype(int)-(r< -e).astype(int)
    c,w=map(np.column_stack,zip(*(rotate(z,k) for k in (1,2,4))))
    f=np.c_[f,(z==-1).mean(1),(z==0).mean(1),(z==1).mean(1),w]
    return dict(common=f,signed=np.c_[f,c],absolute=np.c_[f,abs(c)],both=np.c_[f,c,abs(c)])

def main():
    a=np.array([[0,1,-1,0,1,-1,0]])
    f,w=rotate(a,1);g,v=rotate(a[:,::-1],1)
    np.testing.assert_equal(w,v)
    np.testing.assert_equal(f,-g)
    assert f[0]!=0
'''+s[b:]
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_absolute=ci(h,M['absolute'])")
s=s.replace("different_common=int(sum(h!=M['common'])),","different_common=int(sum(h!=M['common'])),different_absolute=int(sum(h!=M['absolute'])),")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","nonzero_circulation=int(sum(np.any(F['signed'][E,-3:]!=0,1)))")
exec(compile(s,str(src),'exec'))
