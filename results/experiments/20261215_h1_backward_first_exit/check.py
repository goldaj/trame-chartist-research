from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def exits(a):
    d=a[:,:-1][:,::-1]-a[:,-1,None];j=np.arange(1,a.shape[1])
    v=.25*np.ptp(a,axis=1,keepdims=True)
    U=d>v;D=-d>v
    n=a.shape[1]
    first=np.c_[np.min(np.where(U,j,n),1),np.min(np.where(D,j,n),1)]
    last=np.c_[np.max(np.where(U,j,-1),1),np.max(np.where(D,j,-1),1)]
    got=first<n
    np.testing.assert_equal(last>=0,got)
    assert np.all(last[got]>=first[got])
    return first,np.where(got,last,n),got

def grams(a):
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    i,j,g=exits(a);sorted_i=np.sort(i,axis=1);k=g.sum(1)
    return dict(common=f,first=np.c_[f,i/24,g],unsigned=np.c_[f,sorted_i/24,k>0,k>1],oldest=np.c_[f,j/24,g])
def main():
    a=np.array([[4,-3,1,0],[1,-3,4,0],[0,0,0,0]])
    a0=a[:2];np.testing.assert_equal(np.sort(a0,axis=1)[0],np.sort(a0,axis=1)[1])
    f,j,g=exits(a)
    np.testing.assert_equal(f[:2],[[3,2],[1,2]])
    np.testing.assert_equal(f[-1],[4,4])
'''+s[b:]
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_unsigned=ci(h,M['unsigned']),ci_oldest=ci(h,M['oldest'])")
s=s.replace("different_common=int(sum(h!=M['common'])),","different_common=int(sum(h!=M['common'])),different_unsigned=int(sum(h!=M['unsigned'])),")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","both_touched=int(sum(F['first'][E,-2:].sum(1)==2)),one_touched=int(sum(F['first'][E,-2:].sum(1)==1)),changed_extreme=int(sum(np.any(F['first'][E,-4:]!=F['oldest'][E,-4:],1)))")
exec(compile(s,str(src),'exec'))
