from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def tokens(A):
    r=np.log(A[:,:,3]/A[:,:,0])
    R=np.sign(r).reshape(len(A),6,4).sum(2)
    U=np.c_[np.log(A[:,-1,3]/A[:,0,0]),np.log(A[:,:,1].max(1)/A[:,:,2].min(1)),r.std(1),R.sum(1)]
    bag=np.sort(R,axis=1)
    np.testing.assert_equal(bag,np.sort(R[:,::-1],axis=1))
    return dict(common=U,word=np.c_[U,R],bag=np.c_[U,bag])

def main():
    a=np.ones((1,24,5))
    a[:,0:4,3]=2
    z=tokens(a)
    assert not np.array_equal(z['bag'][:,4:],z['word'][:,4:])
    from sklearn.neighbors import KDTree
'''+s[b:]
s=s.replace('x[:,3],o','x,o').replace('x[:j,3],o','x[:j],o').replace('x[:j-1,3],o','x[:j-1],o')
s=s.replace('F=grams(np.log(A))','F=tokens(A)')
s=s.replace("w=q.copy();w[E]=tr.fit(u,q,y,T,E);P[name]=w",'''w=q.copy();w[E]=tr.fit(u,q,y,T,E);P['ridge_'+name]=w
            I=KDTree(u[T],leaf_size=40,metric='euclidean').query(u[E],k=64,return_distance=False)
            k=q.copy();k[E]=np.clip(q[E]+0.5*((y[T]-q[T])[I].mean(1)),0,1);P['near_'+name]=k''')
s=s.replace("different_common=int(sum(h!=M['common'])),","different_common=int(sum(h!=M['near_common' if name.startswith('near_') else 'ridge_common'])),")
s=s.replace("ci_reflection=ci(h,M['reflection']),ci_common=ci(h,M['common'])",
'''ci_bag=ci(h,M['near_bag' if name.startswith('near_') else 'ridge_bag']),
              ci_common=ci(h,M['near_common' if name.startswith('near_') else 'ridge_common'])''')
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))",
    "different_word=int(sum(np.any(F['word'][E,4:]!=F['bag'][E,4:],axis=1)))")
exec(compile(s,str(src),'exec'))
