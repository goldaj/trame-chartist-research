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
DIRECTIONS=((1,0),(-1,0),(0,1),(0,-1))
def decode(W):
    a=x=y=z=last_btc=0;S=[]
    for i,k in enumerate(W,1):
        if k<0:continue
        X,Y=DIRECTIONS[k]
        a+=x*Y-y*X;z+=2*x*Y
        x+=X;y+=Y
        if X:last_btc=X
        if S and S[-1]^1==k:S.pop()
        else:S.append(k)
        if x==0 and y==0:
            assert a==z
            return i,a,len(S),last_btc
    return 0,0,0,0
def run(ref,dirs):
    A=[2,1,3,1,2,0,3,0]
    assert decode(A)==(8,0,8,1) and decode(A+[0,1])==decode(A)
    assert decode([0,-1,1])==(3,0,0,-1)
    A=load("BTCUSDT",dirs); B=load("ETHUSDT",dirs)
    S=set(A)&set(B)
    E=np.array([u for u in sorted(S) if all(u-d*3600 in S for d in range(15))],dtype=np.int64)
    assert np.all(np.diff(E)>0)
    X=np.log(np.asarray([[[g[t-d*3600] for d in range(14,-1,-1)] for t in E] for g in (A,B)]))*1e4
    R=np.diff(X,axis=2)
    assert np.isfinite(R).all()
    U=np.abs(R[0]); V=np.abs(R[1])/2
    W=np.where((U>V)&(U>5),np.where(R[0]>0,0,1),np.where((V>U)&(V>5),np.where(R[1]>0,2,3),-1))
    J,A,S,P=np.asarray([decode(w) for w in W]).T
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as g:
        z=g['t'];assert len(z)==43800 and z.max()<dt(13) and np.all(np.diff(z)>0)
        t,i,j=np.intersect1d(z,E+7200,return_indices=True)
        assert np.all(t-3600-E[j]==3600)
        yy=g['y'].astype(bool); p=g['cut']>g['prior']
    Y=yy[i]; base=p[i];ok=base==Y
    ww=.5/np.bincount(yy.astype(int),minlength=2)[yy.astype(int)]
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    cut=float(w@ok); glob=float(ww@(p==yy))
    g=np.unique((t-3600)//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==v)) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        pred=np.where(m&(v!=0),v>0,base)
        d=(pred==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==b)) for b in (False,True)])
        return dict(n=int(m.sum()),mask_errors=int((m&~ok).sum()),
            oracle=glob+float(ww[i]@(m&~ok)),ba=cut+float(w@d),gl=glob+float(ww[i]@d),
            repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    hit=J[j]>0;flat=hit&(A[j]==0);res=flat&(S[j]>0)
    return dict(n=len(i),local_cut=cut,global_cut=glob,residue=assess(res,P[j]),zero=assess(flat,P[j]),
       return_any=assess(hit,P[j]),same_last_btc=assess(res,np.sign(R[0,j,-1])),emission_count=np.bincount(J[j],minlength=15).tolist())
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
