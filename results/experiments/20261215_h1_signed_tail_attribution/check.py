from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def shells(r,k):
    d=np.abs(r)
    t=np.partition(d,r.shape[1]-k,axis=1)[:,-k,None]
    q=d>=t
    v=np.maximum(d.sum(1),1e-12)
    z=np.c_[(r*q).sum(1)/v,(r*~q).sum(1)/v]
    np.testing.assert_allclose(z.sum(1),r.sum(1)/v,atol=1e-14)
    return z,np.c_[(d*q).sum(1)/v,q.mean(1)]
def grams(a):
    r=np.diff(a,axis=1)
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(r).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1),np.sqrt(np.mean(r*r,axis=1)),
        np.abs(r).max(1)/np.maximum(np.abs(r).sum(1),1e-12)]
    z,v=shells(r,6)
    return dict(common=f,signed=np.c_[f,z],absolute=np.c_[f,abs(z)],concentration=np.c_[f,v])

def main():
    a=np.array([[3.,-2,-2,1]])
    x,v=shells(a,1);y,w=shells(-a,1)
    assert a.sum()==0 and x[0,0]!=0
    np.testing.assert_equal(x,-y)
    np.testing.assert_equal(v,w)
'''+s[b:]
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_absolute=ci(h,M['absolute']),ci_concentration=ci(h,M['concentration'])")
s=s.replace("different_common=int(sum(h!=M['common'])),","different_common=int(sum(h!=M['common'])),different_absolute=int(sum(h!=M['absolute'])),")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","opposite_core_tail=int(sum(F['signed'][E,-2]*F['signed'][E,-1]<0)),ties=int(sum(F['concentration'][E,-1]>6/23))")
exec(compile(s,str(src),'exec'))
