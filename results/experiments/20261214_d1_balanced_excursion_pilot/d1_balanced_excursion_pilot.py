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
                Z[end]=float(a[4])
    return Z
def tokens(R):
    S=np.sign(R)
    cross=(S[:,0]==-S[:,1])&(S[:,2]==-S[:,3])&(S[:,0]==-S[:,2])&(S[:,0]!=0)
    tight=(3*np.abs(R[:,0]+R[:,1])<=np.abs(R[:,0]))&(3*np.abs(R[:,2]+R[:,3])<=np.abs(R[:,2]))
    return cross&tight,cross,S[:,2]
def run(ref,dirs):
    A=np.array([[30,-20,-30,20],[-30,20,30,-20],[30,-19,-30,20],[30,-30,30,-30]])
    m,c,v=tokens(A)
    assert m.tolist()==[True,True,False,False] and c.tolist()==[True,True,True,False] and v[:2].tolist()==[-1,1]
    G=load("BTCUSDT",dirs)
    S=set(G)
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(17))],dtype=np.int64)
    L=np.log(np.asarray([[G[u-k*14400] for k in range(4,-1,-1)] for u in E]))*1e4
    R=np.diff(L,axis=1)
    mask,cross,z=tokens(R)
    for a,b in zip(tokens(R[:11]),(mask,cross,z)): assert np.array_equal(a,b[:11])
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
    m=mask[j]
    return dict(n=len(i),local_twin=B,global_twin=glob,tight=assess(m,z[j]),flipped=assess(m,-z[j]),
                loose=assess(cross[j],z[j]),last=assess(m,np.sign(R[j,-1])))
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
