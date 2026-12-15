from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="20f7321a08f8a5d046e6ea10fa46e0debfd8a46e498f5e17539d22dee46a5821"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='def grams(A):'
s=s.replace(needle,'''def reduce(H,L):
    n=H.shape[1];t=np.triu(np.ones((n,n),bool),1);i,j=np.triu_indices(n,1)
    M=(np.ones(len(i),bool),j-i<=6,j>=n-n//4)
    def cover(E):
        paths=np.zeros_like(E)
        for k in range(1,n-1): paths|=E[:,:,k,None]&E[:,None,k,:]
        assert not np.any(paths&~E)
        return E&~paths,paths.sum((1,2))
    E=(H[:,:,None]<L[:,None,:])&t;A,du=cover(E)
    G=(H[:,None,:]<L[:,:,None])&t;B,dd=cover(G)
    C=A[:,i,j].astype(np.int8)-B[:,i,j]
    f=np.c_[*[C[:,m].mean(1) for m in M]]
    P=du+dd
    _,u=order(H,L)
    np.testing.assert_equal(f[P==0],u[P==0])
    return f,P
'''+needle)
needle='    return dict(common=f,oriented=np.c_[f,u],reversed=np.c_[f,w])'
s=s.replace(needle,'''    c,m=reduce(H,L);v,_=reduce(H[:,k],L[:,k])
    return dict(common=f,oriented=np.c_[f,u],reversed=np.c_[f,w],covers=np.c_[f,c],covers_inverse=np.c_[f,v],removed=m)
''')
s=s.replace('        for name,f in F.items():','        for name,f in F.items():\\n            if name=="removed":continue')
s=s.replace("ci_common=ci(h,M['common'])","ci_common=ci(h,M['common']),ci_cover_inv=ci(h,M['covers_inverse']),ci_all=ci(h,M['oriented'])")
s=s.replace("        out={}",'''        O=M['CUT']|M['oriented']|M['covers_inverse']|M['common'];W=O|M['covers']
        def ba(a):return float((a[z].mean()+a[~z].mean())/2)
        oracle=dict(base=ba(O),full=ba(W),unique=int(sum(W&~O)))
        out={}''')
s=s.replace('scores=out)','scores=out,removed_windows=int(sum(F["removed"][E]>0)),median_removed=float(np.median(F["removed"][E])),oracle=oracle)')
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
