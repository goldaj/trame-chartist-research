from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="82390e0e843c5b7cee4aecb6aacf36551215ab47b54bf48071c588bf2420093f"
s=src.read_text()
a=s.index('    W=np.rint');b=s.index("\n'''+s[b:]",a)
s=s[:a]+'''    C=[];E=[];T=[]
    for i,j in zip([0]+R,R+[24]):
        X=a[i:j];low=float(X[:,2].max());high=float(X[:,1].min())
        assert low<=high
        C.append((low+high)/2)
        E.append((X[:,2].min()+X[:,1].max())/2)
        if j<24:
            assert a[j,2]>high or a[j,1]<low
            T.append(1 if a[j,2]>high else -1)
    np.testing.assert_equal(np.sign(np.diff(C)),T)
    def parse(X):
        d=np.sign(np.diff(X))
        if not k:return [0,0,0,0,0]
        from itertools import groupby
        return [d[0],d[-1],d.mean(),float(np.mean(d[1:]!=d[:-1])) if k>1 else 0,
            max(sum(1 for _ in z) for _,z in groupby(d))/k]
    g=[np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min()),
       np.std(np.log(a[:,3]/a[:,0])),np.log1p(a[:,4].sum()),k/23,last/23]
    return np.r_[g,parse(C),parse(E),parse(C[:1]+C[1:-1][::-1]+C[-1:] if len(C)>1 else C)]
'''+s[b:]
s=s.replace('(16,)','(21,)').replace('np.zeros(16)','np.zeros(21)')
s=s.replace("'grid':np.c_[X[:,:6],X[:,11:16]]","'envelope':np.c_[X[:,:6],X[:,11:16]],'flipped':np.c_[X[:,:6],X[:,16:21]]")
s=s.replace("ci_grid=ci(h,H['grid'])","ci_envelope=ci(h,H['envelope']),ci_flipped=ci(h,H['flipped'])")
s=s.replace("different_clock=int(", "different_flip=int(sum(np.any(abs(X[ev,6:11]-X[ev,16:21])>1e-12,axis=1))),different_clock=int(")
s=s.replace("different_common=int(sum(h!=H['common']))", "different_common=int(sum(h!=H['common'])),different_active=int(sum(h!=H['active']))")
exec(compile(s,str(src),'exec'))
