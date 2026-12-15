from pathlib import Path
import numpy as np
from hashlib import sha256
import sys
parent=Path(sys.argv[1])
assert sha256(parent.read_bytes()).hexdigest()=="1233dfcca13d6bb5d095af7e965a5d9b1898b3e5810532196b5ddae719ec1520"
s=parent.read_text()
a=s.index('def gather');b=s.index('def main')
s=s[:a]+'''def gather(t,x,anchor):
    k=anchor[:,None]+tr.H1*np.arange(-23,1)
    j=np.minimum(np.searchsorted(t,k),len(t)-1)
    return x[j],(t[j]==k).all(1)

def cut(a):
    t=[];lo,hi=a[0,2],a[0,1]
    for j in range(1,len(a)):
        l,h=a[j,2],a[j,1]
        if max(lo,l)>min(hi,h):
            t.append(j);lo,hi=l,h
        else:lo,hi=max(lo,l),min(hi,h)
    return t

def token(a):
    R=cut(a);k=len(R);last=R[-1] if k else 0
    W=np.rint(np.linspace(0,last,k+1)).astype(int)[1:] if k else []
    assert len(set(W))==k and (not k or W[-1]==last)
    def parse(X):
        d=[];var=[]
        for i,j in zip([0]+list(X),list(X)+[24]):
            A=a[i:j];d.append(np.log(A[-1,3]/A[0,0]))
            var.append(max(0,np.log(A[:,1].min()/A[:,2].max())))
        return [np.mean(d),d[-1]-d[0],np.mean(var),var[-1]-var[0],np.mean(np.asarray(d)>0)]
    g=[np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min()),
       np.std(np.log(a[:,3]/a[:,0])),np.log1p(a[:,4].sum()),k/23,last/23]
    return np.r_[g,parse(R),parse(W)]
'''+s[b:]
a=s.index('    a=np.ones');b=s.index('    f=Path',a)
s=s[:a]+'''    a=np.tile([10.,11.,9.,10.,0.],(24,1))
    a[6]=[12.,13.,12.,13.,0.]
    a[9]=[7.,8.,6.,8.,0.]
    assert cut(a[:7])==[6] and cut(a)[:1]==[6] and len(cut(a))==4
    np.testing.assert_equal(token(a).shape,(16,))
'''+s[b:]
a=s.index('    X=np.stack');b=s.index('    R={}',a)
s=s[:a]+'''    X=np.stack([token(a) if k else np.zeros(16) for a,k in zip(A,ok)])
    F={'common':X[:,:6],'active':X[:,:11],'grid':np.c_[X[:,:6],X[:,11:16]]}
'''+s[b:]
s=s.replace("w=q.copy();w[ev]=tr.fit(f,q,y,train,ev);P[name]=w","""a=f[train];z=(f-a.mean(0))/np.maximum(a.std(0),1e-9)
            np.testing.assert_allclose(z[train].mean(0),0,atol=1e-7)
            w=q.copy();w[ev]=tr.fit(z,q,y,train,ev);P[name]=w""")
s=s.replace("ci_rolled=ci(h,H['rolled'])","ci_grid=ci(h,H['grid']),different_common=int(sum(h!=H['common']))")
a=s.index('crossed=int(');b=s.index('scores=scr)',a)
s=s[:a]+'''crossed=int(sum(X[ev,4]>0)),different_clock=int(sum(np.any(abs(X[ev,6:11]-X[ev,11:16])>1e-12,axis=1))),'''+s[b:]
exec(compile(s,str(parent),'exec'))
