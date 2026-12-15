import sys,hashlib
from pathlib import Path
import numpy as np,json
args=sys.argv.copy()
def read(path,h,pat,args0):
    q=Path(path).read_bytes().rstrip(b'\n')+b'\n'
    assert hashlib.sha256(q).hexdigest()==h
    sys.argv=args0
    d={};exec(compile(q.decode().split(pat,1)[0],path,'exec'),d);return d
V=read(args[5],'61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7','\ns=s[s.index("out=',args[:5])
F=read(args[7],'d144a9d13b8f5903d16f08d27f8114b971d2d7bc77de33641e1baf19559c5af0',"out={'n_train'",args[:4]+[args[6]])
for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],F[k])
def route(t,b,q,p,x,good):
    old={int(k):i for i,k in enumerate(t)}
    sign=np.sign(x);side=np.where(q>p,1,-1);can=(q>p)!=(b>p)
    ago=np.array([old.get(t0-7*86400,-1) for t0 in t])
    eligible=good&can
    supported=eligible&(sign==side)
    lag=(ago>=0)&good[np.maximum(ago,0)]&can&(side==sign[np.maximum(ago,0)])
    return eligible,supported,lag
t0=np.arange(9)*86400; z=np.zeros(9);u=np.ones(9);ok=np.ones(9,dtype=bool)
V0=route(t0,z,u,u*.5,u,ok)
assert not V0[2][6] and V0[2][7]
q=u.copy();q[8]=-1
V1=route(t0,z,u,u*.5,q,ok)
np.testing.assert_equal(V0[2],V1[2]);np.testing.assert_equal(V0[1][:-1],V1[1][:-1])
t=V['o'];p=V['p'];y=V['y'];b=V['base']
vote=np.median(np.stack([v for k,v in V['arms'].items() if k!='TWIN']),axis=0)
x=F['X'][:,10:12].mean(1)
elig,A,L=route(t,b,vote,p,x,F['ok'])
arms=dict(TWIN=b,raw=vote,same_support=np.where(elig&(x!=0),vote,b),funding=np.where(A,vote,b),delayed=np.where(L,vote,b))
out={}
for o,c,label in [(1609459200,1625097600,'S1'),(1625097600,1640995200,'S2'),(1609459200,1640995200,'year')]:
    m=(t>=o)&(t<c);Y=y[m];B=(b[m]>p[m])==Y
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    jj=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[jj].sum(1)
    jj,ds=jj[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        z=W[m];hit=(z>p[m])==Y;d=hit.astype(int)-B.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float(w[hit].sum()),brier=float(np.square(z-Y).mean()),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  oracle=float(w[hit|B].sum()),ci_pp=(100*np.quantile((num[jj].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[label]=dict(n=int(sum(m)),scores=R)
print(json.dumps(out,indent=2))
