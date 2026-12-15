from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def order(H,L):
    n=H.shape[1];i,j=np.triu_indices(n,1)
    up=H[:,i]<L[:,j];down=H[:,j]<L[:,i]
    assert not np.any(up&down)
    F=up.astype(np.int8)-down
    M=(np.ones(len(i),bool),j-i<=6,j>=n-n//4)
    return np.column_stack([np.mean(abs(F[:,m]),1) for m in M]),np.column_stack([np.mean(F[:,m],1) for m in M])
def grams(A):
    a=np.log(A[:,:,3])
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    H,L=A[:,:,1],A[:,:,2]
    k=np.r_[np.arange(H.shape[1]-2,-1,-1),H.shape[1]-1]
    d,u=order(H,L);e,w=order(H[:,k],L[:,k])
    np.testing.assert_equal(d[:,0],e[:,0])
    f=np.c_[f,d]
    return dict(common=f,oriented=np.c_[f,u],reversed=np.c_[f,w])
def main():
    HH=np.array([[1,4,7,4]]);L=HH-1
    d,u=order(HH,L);e,w=order(HH[:,[2,1,0,3]],L[:,[2,1,0,3]])
    assert d[0,0]==e[0,0] and u[0,0]>0>w[0,0]
'''+s[b:]
s=s.replace('x[:,3],o','x,o').replace('x[:j,3],o','x[:j],o').replace('x[:j-1,3],o','x[:j-1],o')
s=s.replace('F=grams(np.log(A))','F=grams(A)')
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_reverse=ci(h,M['reversed'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","changed_order=int(sum(np.any(F['oriented'][E,-3:]!=F['reversed'][E,-3:],1))),mean_disjoint=float(np.mean(F['common'][E,5]))")
exec(compile(s,str(src),'exec'))
