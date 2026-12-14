from datetime import datetime,timezone
from pathlib import Path
import numpy as np,zipfile,io,csv,hashlib,sys,json
def dt(m):return int(datetime(2021+(m==13),1 if m==13 else m,1,tzinfo=timezone.utc).timestamp())
def load(ticker,dirs):
    Z={}
    for m in (1,2,3,4,5,6,8,9,10,11,12):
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
ORDERS={'AABB':1,'BBAA':1,'ABBA':2,'BAAB':2,'ABAB':4,'BABA':4}
def cert(A,B):
    if min(len(A),len(B))<2:return 0,0,0
    e={'A':[A[0],A[-1]],'B':[B[0],B[-1]]}; mask=0
    for s,k in ORDERS.items():
        a,b=iter(e['A']),iter(e['B'])
        t=[next(a if u=='A' else b) for u in s]
        if all(x<=y for x,y in zip(t,t[1:])):mask|=k
    vote=[]
    for rev in (False,True):
        s=''.join(v for _,v in sorted([(t,j) for j in ('A','B') for t in e[j]],
                   key=lambda a:(a[0], (a[1]=='A') if rev else (a[1]=='B'))))
        vote.append(ORDERS[s])
    assert mask&vote[0] and mask&vote[1]
    return mask,*vote

def tokenize(A,B):
    R=[]
    for direction in (1,-1):
        R.append(np.array([cert(np.flatnonzero(direction*x>20),np.flatnonzero(direction*y>40)) for x,y in zip(A,B)]))
    P,N=R
    return (P==4).astype(int)-(N==4).astype(int),P,N
def run(ref,dirs):
    assert cert([0,2],[0,2])==(6,4,4)
    assert cert([0,3],[1,4])==(4,4,4)
    assert cert([1,4],[0,3])==(4,4,4)
    G=load("BTCUSDT",dirs);P=load("ETHUSDT",dirs);S=G.keys()&P.keys()
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(23))],dtype=np.int64)
    def data(H):return np.diff(np.log(np.asarray([[H[u-k*3600] for k in range(22,-1,-1)] for u in E]))*1e4,axis=1)
    A,B=data(G),data(P)
    assert np.isfinite(A).all() and np.isfinite(B).all()
    V,C,D=tokenize(A,B)
    assert np.array_equal(tokenize(A[:11],B[:11])[0],V[:11])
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
    W=V[j,0]
    pos=C[j,0];neg=D[j,0]
    ambiguous=((pos&4!=0)&(pos!=4))|((neg&4!=0)&(neg!=4))
    return dict(n=len(i),local_twin=B,global_twin=glob,
         ambiguity_cross=int(ambiguous.sum()),opposite_certified=int(((pos==4)&(neg==4)).sum()),
         false_global_consensus=int((np.any(((C[j,1:]==4).all(1)&(pos!=4), (D[j,1:]==4).all(1)&(neg!=4)),axis=0)).sum()),
         certified=assess(W!=0,W),fixed_BTC_first=assess(V[j,1]!=0,V[j,1]),fixed_ETH_first=assess(V[j,2]!=0,V[j,2]),
         same_net=assess(W!=0,np.sign(A[j].sum(1))))
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
