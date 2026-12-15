import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(5)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='61f2e2ea25b07898fdc9fe0fb1aad13fcfdf285d6c36cd7fd7295ca75643b8c7'
exec(compile(src.decode().split('\ns=s[s.index("out=',1)[0],"depth/pinned","exec"))
def route(t,h,y,M,sided):
    B=M[:,0];route=np.zeros(len(t),int)
    for i,k in enumerate(t):
        if k<1577836800:continue
        L=(t>=max(k-45*86400,1577836800))&(h<k)
        if sided:L &= B==B[i]
        change=M[L]!=B[L,None];d=change.sum(0)
        delta=np.sum(change*np.where((B[L]==y[L])[:,None],-1,1),axis=0)
        s=np.where((d>=5)&(M[i]!=B[i]),delta/(d+8),-1.)
        s[0]=0.
        assert not L.any() or max(h[L])<k
        route[i]=int(np.argmax(s))
    return route
tt=np.r_[np.arange(12),13]*86400+1577836800
hh=tt+86400;yy=np.ones(len(tt),bool);mm=np.stack([~yy,yy],axis=1)
rx=route(tt,hh,yy,mm,True)
assert rx[5]==0 and rx[6]==1
yy[5]=False
assert route(tt,hh,yy,mm,True)[6]==rx[6]
P=np.stack(list(arms.values()),axis=1)
S=P>p[:,None];I=np.arange(len(t));names=list(arms)
assert names[0]=='TWIN'
aa=route(o,t,y,S,True);bb=route(o,t,y,S,False)
Q=dict(TWIN=P[:,0],sided=P[I,aa],pooled=P[I,bb],vote=np.median(P[:,1:],axis=1))
out={}
for yr in (2020,2021):
    m=years==yr
    Y=y[m];B=S[m,0]==Y;O=(S[m]==Y[:,None]).any(1)
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    jj=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[jj].sum(1)
    jj,ds=jj[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in Q.items():
        z=W[m];hit=(z>p[m])==Y;d=hit.astype(int)-B.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float(w[hit].sum()),brier=float(np.square(z-Y).mean()),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  net_oracle_fraction=float(np.dot(w,d)/w[O&~B].sum()),
                  ci_pp=(100*np.quantile((num[jj].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[yr]=dict(n=int(sum(m)),oracle=float(w[O].sum()),scores=R)
print(json.dumps(out,indent=2))
