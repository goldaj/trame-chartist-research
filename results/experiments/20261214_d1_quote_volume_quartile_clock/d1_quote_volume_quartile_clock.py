from datetime import datetime,timezone
from pathlib import Path
import numpy as np,zipfile,io,csv,hashlib,sys,json
def dt(m):return int(datetime(2021+(m==13),1 if m==13 else m,1,tzinfo=timezone.utc).timestamp())
def load(ticker,dirs):
    Z={}
    for m in range(1,13):
        f=f'{ticker}-1h-2021-{m:02}.zip'
        p=next(x/f for x in dirs if (x/f).exists())
        sha=Path(str(p)+'.CHECKSUM').read_text().split()[0]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
        with zipfile.ZipFile(p) as z,io.TextIOWrapper(z.open(f.replace('.zip','.csv'))) as r:
            for a in csv.reader(r):
                t=int(a[0]);assert dt(m)<=t//1000<dt(m+1) and t%3600000==0
                end=t//1000+3600
                if end>=dt(13) or int(a[6])!=t+3599999:continue
                assert end not in Z
                Z[end]=[float(a[4]),float(a[7]),float(a[8])]
    return Z
def bounds(V):
    C=np.cumsum(V,axis=1)
    return 1+np.column_stack([np.argmax(C>=C[:,[-1]]*j/4,axis=1) for j in (1,2,3)])
def tokens(L,I):
    B=np.column_stack([np.zeros(len(L),dtype=int),I,np.full(len(L),22)])
    m=np.all(np.diff(B,axis=1)>0,axis=1)
    seg=np.diff(np.take_along_axis(L,B,axis=1),axis=1)
    return m,np.where(m,np.sign(np.sign(seg).sum(axis=1)),0)
def run(ref,dirs):
    Z=np.tile(np.ones(22),(2,1))*2
    Z[0,:7]=3;Z[0,-7:]=1;Z[1]=Z[0,::-1]
    a=bounds(Z)
    assert Z[0].sum()==Z[1].sum() and not np.array_equal(a[0],a[1])
    assert np.array_equal(bounds(Z*2),a)
    G=load("BTCUSDT",dirs)
    S=set(G)
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(23))],dtype=np.int64)
    A=np.asarray([[G[u-k*3600] for k in range(22,-1,-1)] for u in E])
    assert np.isfinite(A).all() and (A[:,:,0]>0).all() and (A[:,:,1:]>=0).all() and np.all(A[:,1:,1:].sum(axis=1)>0)
    L=np.log(A[:,:,0])
    V=A[:,1:,1]; N=A[:,1:,2]
    Q=bounds(V);M=bounds(V[:,::-1]);K=bounds(N)
    F=np.tile([6,11,17],(len(L),1))
    seq=[tokens(L,x) for x in (Q,M,K,F)]
    assert np.array_equal(Q[:10],bounds(V[:10]))
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        t=g['t'];assert len(t)==1826 and t.max()<dt(13) and np.all(t%86400==0)
        q,i,j=np.intersect1d(t,E+86400+3600,return_indices=True)
        assert np.all(q-86400-E[j]==3600)
        yy=g['y'].astype(bool); p=g['additive']>g['prior']
    Y=yy[i]; base=p[i];ok=base==Y
    ww=.5/np.bincount(yy.astype(int),minlength=2)[yy.astype(int)]
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    B=float(w@ok); glob=float(ww@(p==yy))
    g=np.unique((q-86400).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==v)) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        pred=np.where(m&(v!=0),v>0,base)
        d=(pred==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==b)) for b in (False,True)])
        return dict(n=int(m.sum()),mask_errors=int((m&~ok).sum()),
            oracle=glob+float(ww[i]@(m&~ok)),ba=B+float(w@d),gl=glob+float(ww[i]@d),
            repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    CV={k:assess(m[j],v[j]) for k,(m,v) in zip(('volume','mirror','trades','fixed'),seq)}
    for k,(m,v) in zip(('volume','mirror','trades','fixed'),seq):CV[k]['directional']=int((m[j]&(v[j]!=0)).sum())
    return dict(n=len(i),local_twin=B,global_twin=glob,
         changed_bounds_vs_fixed=int(np.any(Q[j]!=F[j],axis=1).sum()),
         changed_bounds_vs_mirror=int(np.any(Q[j]!=M[j],axis=1).sum()),
         differs_token_vote_vs_fixed=int((seq[0][1][j]!=seq[-1][1][j]).sum()),
         net=assess(np.ones(len(j),dtype=bool),np.sign(L[j,-1]-L[j,0])),**CV)
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
