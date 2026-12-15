from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="605554e6944fb8587c24c478f7746f896c738c1294a491817ef984a5dfef8588"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,"""needle='    return dict(common=f,post=np.c_[f,u],pre=np.c_[f,z])'
assert s.count(needle)==1
s=s.replace(needle,'''    I=np.arange(12,22)
    v0=np.median(v[:,I[:,None]+np.arange(-12,0)],axis=2)
    shock=(v0>0)&(v[:,I]>=2*v0)
    n=shock.sum(1)
    r=np.diff(a,axis=1,prepend=a[:,:1]);mu=np.abs(r[:,1:]).mean(1)
    S=shock*np.sign(body[:,I]);nn=np.maximum(n,1)
    def rate(j,k,original):
        mass=np.zeros_like(r);count=np.zeros_like(r)
        for t in (j,k):
            mass[:,I+t]+=S;count[:,I+t]+=shock
        weighted=mass/np.maximum(count,1)
        assert np.all(abs(weighted)<=1)
        x=(weighted*r).sum(1)/nn/np.maximum(mu,1e-12)
        clean=count.max(1)<=1
        np.testing.assert_allclose(x[clean],original[clean,1],atol=1e-13)
        return x,~clean
    q,A0=rate(1,2,u);b,B0=rate(-4,-3,z)
    np.testing.assert_equal(A0,B0)
    return dict(common=f,post=np.c_[f,u],pre=np.c_[f,z],fair_post=np.c_[f,u[:,0],q],fair_pre=np.c_[f,z[:,0],b],mask=A0[:,None])
''')
s=s.replace('        for name,f in F.items():','        for name,f in F.items():\\n            if name=="mask":continue')
s=s.replace("ci_pre=ci(h,M['pre'])","ci_pre=ci(h,M['pre']),ci_fair_pre=ci(h,M['fair_pre']),ci_naive_post=ci(h,M['post'])")
s=s.replace("        out={}",'''        O=M['CUT']|M['post']|M['fair_pre']|M['common'];W=O|M['fair_post']
        def ba(a):return float((a[z].mean()+a[~z].mean())/2)
        oracle=dict(base=ba(O),full=ba(W),unique=int(sum(W&~O)))
        out={}''')
s=s.replace('scores=out)','scores=out,overlap=int(sum(F["mask"][E,0])),oracle=oracle)')
exec(compile(s,str(src),'exec'))""")
exec(compile(s,str(src),'exec'))
