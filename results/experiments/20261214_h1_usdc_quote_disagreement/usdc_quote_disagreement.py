from datetime import datetime,timezone
from pathlib import Path
import numpy as np,zipfile,io,csv,hashlib,sys,json
def month_utc(m):return int(datetime(2021+(m==13),1 if m==13 else m,1,tzinfo=timezone.utc).timestamp())
def load(ticker,dirs):
    Z={}
    for m in range(1,13):
        f=f'{ticker}-1h-2021-{m:02}.zip'
        p=next(x/f for x in dirs if (x/f).exists())
        sha=Path(str(p)+'.CHECKSUM').read_text().split()[0]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
        with zipfile.ZipFile(p) as z,io.TextIOWrapper(z.open(f.replace('.zip','.csv'))) as r:
            for a in csv.reader(r):
                t=int(a[0]);assert month_utc(m)<=t//1000<month_utc(m+1) and t%3600000==0
                end=t//1000+3600
                if end>=month_utc(13) or int(a[6])!=t+3599999:continue
                assert end not in Z
                Z[end]=float(a[4])
    return Z
import sys,hashlib,gzip,json,csv,datetime as dt
SH={2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def load_bitstamp(p,year):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SH[year]
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,2),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close'])
    A=A.reshape(-1,60,2);good=np.isfinite(A).all(axis=(1,2))
    t=np.flatnonzero(good)+(int(epoch.timestamp())//3600)
    B=A[good];assert np.all(B>0)
    return t,np.log(B[:,:,1]/B[:,0,0,None])*1e4
def run(ref,spot,dirs):
    A=load("BTCUSDT",dirs); C=load("USDCUSDT",dirs)
    S,Q=load_bitstamp(spot,2021)
    BS={int((t+1)*3600):x for t,x in zip(S,Q[:,-1])}
    endpoints=[u for u in sorted(set(A)&set(C)&set(BS)) if u-3600 in A and u-3600 in C and u-7200 in C]
    E=np.array(endpoints,dtype=np.int64)
    assert np.all(np.diff(E)>0)
    d=np.log([A[u]/A[u-3600] for u in E])
    q=np.log([C[u]/C[u-3600] for u in E])
    lag=np.log([C[u-3600]/C[u-7200] for u in E])
    sp=np.sign([BS[u] for u in E])
    s=np.sign(d-q); direct=np.sign(d); old=np.sign(d-lag)
    near=(s*direct<0)
    late=(old*direct<0)
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as g:
        z=g['t'];assert len(z)==43800 and z.max()<month_utc(13) and np.all(np.diff(z)>0)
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
    def assess(m,S):
        r={"mask":int(m.sum()),"oracle":glob+float(ww[i]@(m&~ok)),"cut_errors":int((m&~ok).sum())}
        for k,v in S:
            pred=np.where(m&(v!=0),v>0,base)
            d=(pred==Y).astype(int)-ok.astype(int)
            sums=np.stack([np.bincount(g,weights=d*(Y==b)) for b in (False,True)])
            r[k]=dict(ba=cut+float(w@d),gl=glob+float(ww[i]@d),repairs=int((d>0).sum()),
                      harms=int((d<0).sum()),ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
        return r
    return dict(n=len(i),local_cut=cut,global_cut=glob,overlap=int((near[j]&late[j]).sum()),
        current=assess(near[j],[(k,v[j]) for k,v in (("synthetic",s),("direct",direct),("bitstamp",sp))]),
        lagged=assess(late[j],[("synthetic",old[j])]))

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2]),list(map(Path,sys.argv[3:]))),indent=2,allow_nan=False))
