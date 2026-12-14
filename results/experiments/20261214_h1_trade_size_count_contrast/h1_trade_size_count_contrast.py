from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

from datetime import datetime, timezone
import zipfile,io,csv
START=int(np.datetime64('2021-01-01','s').astype(int))
FLOOR=int(np.datetime64('2020-10-01','s').astype(int))
END=int(np.datetime64('2022-01-01','s').astype(int))

def load_market(ticker, folder):
    out={}
    for year,months in ((2020,range(1,13)),(2021,range(1,13))):
        for m in months:
            f=folder/f"{ticker}-1h-{year}-{m:02}.zip"
            ch=Path(str(f)+".CHECKSUM").read_text().split()[0]
            assert sha(f)==ch
            with zipfile.ZipFile(f) as z, io.TextIOWrapper(z.open(f.name.replace(".zip",".csv"))) as h:
                for q in csv.reader(h):
                    x=int(q[0]); t=x//1000+3600
                    a=datetime.fromtimestamp(x/1000,timezone.utc)
                    assert (a.year,a.month)==(year,m) and x%3600000==0
                    if t>=END or int(q[6])!=x+3599999:continue
                    assert t not in out
                    k=np.array([float(q[4]),float(q[7]),float(q[8])])
                    assert np.isfinite(k).all() and k[0]>0 and k[1]>=0 and k[2]>=0 and k[2]==int(k[2])
                    out[t]=k
    return out


def feat(A,t):
    ks=[t-i*3600 for i in range(25)]
    if not all(x in A for x in ks):return None
    h=np.array([A[x] for x in ks])
    if np.any(h[:,1:]<=0):return None
    h=np.column_stack([h[:,0],h[:,2],h[:,1]/h[:,2]])
    return np.r_[np.log(h[0,0]/h[1,0]),np.log(h[0,1:])-np.median(np.log(h[1:,1:]),axis=0)]

def fixture():
    A={i*3600:(9.,30.,10.) for i in range(60)}
    k=35*3600
    A[k]=(10.,30.,5.)
    x=feat(A,k)
    assert x[1]<0<x[2]
    A[k]=(10.,30.,20.)
    y=feat(A,k)
    assert y[2]<0<y[1] and np.isclose(x[0],y[0])
    A[k+3600]=(20.,90.,40.)
    assert np.array_equal(feat(A,k),y)
    A.pop(k-3600)
    assert feat(A,k) is None

def main(folder,ref):
    fixture()
    A=load_market('BTCUSDT',Path(folder))
    f=Path(ref);assert sha(f)==REFS['H'][3]
    with np.load(f,allow_pickle=False) as g:
        t=g['t'].astype(np.int64)
        assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<END
        b=g['cut']>g['prior']
    o=t-3600
    def from_time(now):
        r=feat(A,int(now)-3600)
        if r is not None:return r
        return np.full(3,np.nan)
    X=np.stack([from_time(s) if s>=1577836800 else np.full(3,np.nan) for s in o])
    L=np.stack([from_time(s-86400) if s>=START else np.full(3,np.nan) for s in o])
    train=(t<START)&np.isfinite(X).all(1)
    keep=(o>=START)&np.isfinite(X).all(1)&np.isfinite(L).all(1)
    lo,hi=np.quantile(X[train,1:],[.25,.75],axis=0)
    amp=np.quantile(np.abs(X[train,0]),.75)
    def states(Q):
        return (Q[:,1]<lo[0])&(Q[:,2]>hi[1]),(Q[:,1]>hi[0])&(Q[:,2]<lo[1])
    large,small=states(X[keep]);lag_large,lag_small=states(L[keep]);U=large|small
    s=np.sign(X[keep,0])
    with np.load(f,allow_pickle=False) as g:y=g['y'].astype(bool)
    Y=y[keep];B=b[keep];ok=B==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    G=np.unique(o[keep]//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(G,weights=Y==v) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,z):
        p=np.where(m&(z!=0),z>0,B)
        d=(p==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(G,weights=d*(Y==v)) for v in (False,True)])
        return dict(tokens=int(m.sum()),directional=int((m&(z!=0)).sum()),repaired=int((d>0).sum()),harmed=int((d<0).sum()),
            ba=float(w@ok+(w@d)),global_oracle=float(ww@(b==y)+ww[keep]@(m&~ok)),
            ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(n=int(keep.sum()),train=int(train.sum()),base=float(w@ok),large=int(large.sum()),small=int(small.sum()),
             primary=assess(U,np.where(large,-s,s)),reverse=assess(U,-s),follow=assess(U,s),
             delayed=assess(lag_large|lag_small,np.where(lag_large,-s,s)),
             price_only=assess(np.abs(X[keep,0])>amp,-s))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
