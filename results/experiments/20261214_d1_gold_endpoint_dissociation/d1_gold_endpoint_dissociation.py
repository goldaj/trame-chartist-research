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
def thirds(X):
    lo=X.min(axis=1);hi=X.max(axis=1)
    z=3*(X[:,-1]-lo); span=hi-lo
    return np.where(z<span,-1,np.where(z>2*span,1,0))
def token(X,G):
    a=thirds(X); q=thirds(X-G)
    return (a!=0)&(a==-q),q
def run(ref,dirs):
    A=np.array([[0.,2.,3.],[0.,2.,3.],[0.,2.,3.]])
    R=np.array([[0.,2.,-1.],[0.,-4.,-1.],[0.,2.,2.]])
    m,q=token(A,A-R)
    assert m.tolist()==[True,False,False]
    m2,q2=token(A+9.,A-R-2.)
    assert np.array_equal(m,m2) and np.array_equal(q,q2)
    assert thirds(np.array([[0.,3.,1.],[0.,3.,2.],[1.,1.,1.]])).tolist()==[0,0,0]
    G=load("BTCUSDT",dirs); P=load("PAXGUSDT",dirs)
    S=G.keys()&P.keys()
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(47))],dtype=np.int64)
    def path(A,delay):
        V=np.asarray([[A[u-delay-k*3600] for k in range(22,-1,-1)] for u in E])
        assert np.isfinite(V).all() and (V>0).all()
        return np.log(V)
    X,Y,P0=path(G,0),path(P,0),path(P,86400)
    m,v=token(X,Y); l,z=token(X,P0)
    d=np.sign(X[:,-1]-X[:,0]);r=np.sign((X-Y)[:,-1]-(X-Y)[:,0])
    f=(d!=0)&(d==-r)
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        t=g['t'];assert len(t)==1826 and t.max()<dt(13) and np.all(t%86400==0)
        q,i,j=np.intersect1d(t,E+86400+3600,return_indices=True)
        assert np.all(q-86400-E[j]==3600)
        yy=g['y'].astype(bool); p=g['additive']>g['prior']
    truth=yy[i]; base=p[i];ok=base==truth
    ww=.5/np.bincount(yy.astype(int),minlength=2)[yy.astype(int)]
    w=.5/np.bincount(truth.astype(int),minlength=2)[truth.astype(int)]
    B=float(w@ok); glob=float(ww@(p==yy))
    g=np.unique((q-86400).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(truth==v)) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        pred=np.where(m&(v!=0),v>0,base)
        d=(pred==truth).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(truth==b)) for b in (False,True)])
        return dict(n=int(m.sum()),mask_errors=int((m&~ok).sum()),
            oracle=glob+float(ww[i]@(m&~ok)),ba=B+float(w@d),gl=glob+float(ww[i]@d),
            repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    return dict(n=len(i),local_twin=B,global_twin=glob,overlap=int((m[j]&l[j]).sum()),return_overlap=int((m[j]&f[j]).sum()),
      relative=assess(m[j],v[j]),usd=assess(m[j],-v[j]),terminal_btc=assess(m[j],np.sign(X[j,-1]-X[j,-2])),
      stale=assess(l[j],z[j]),return_only=assess(f[j],r[j]))
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
