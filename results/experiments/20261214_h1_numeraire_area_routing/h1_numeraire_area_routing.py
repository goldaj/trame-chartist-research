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
def area(A,B):
    a=np.cumsum(A,axis=1)-A;b=np.cumsum(B,axis=1)-B
    return np.cumsum(a*B-b*A,axis=1)
def emit(A,q):
    inside=np.abs(A)>=q
    m=inside.any(axis=1);i=np.argmax(inside,axis=1)
    return np.where(m,i+1,0),np.where(m,np.sign(A[np.arange(len(A)),i]),0)
def build(dirs):
    GS=[load(s,dirs) for s in ('BTCUSDT','ETHUSDT','PAXGUSDT')]
    T=sorted(set.intersection(*(set(g) for g in GS)))
    G=set(T);W=[t for t in T if all(t-i*3600 in G for i in range(8))]
    X=np.log(np.asarray([[[g[t-i*3600] for i in range(7,-1,-1)] for t in W] for g in GS]))*1e4
    R=np.diff(X,axis=2);A,B,C=R[:, :, 1:];D=R[2,:,:-1];assert np.isfinite(R).all()
    e=area(A,B);n=area(A-C,B-C);l=area(A-D,B-D);eC=area(B,C)-area(A,C)
    assert np.allclose(n,e+eC,atol=1e-8,rtol=0) and np.allclose(A-B,(A-C)-(B-C),atol=1e-10,rtol=0)
    return np.asarray(W),e,n,l,np.sign(A[:,-1]-B[:,-1])
def run(ref,dirs):
    W,a,b,c,r=build(dirs)
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref,allow_pickle=False) as g:
        z=g['t'];assert z.max()<dt(13)
        i=np.searchsorted(z,W+7200);j=np.minimum(i,len(z)-1);keep=(i<len(z))&(z[j]==W+7200)
        z=z[j[keep]];j=j[keep];assert np.array_equal(W[keep]+3600,z-3600)
        Y=g['y'][j].astype(bool);cut=g['cut'][j]>g['prior'][j]
    _,gg=np.unique(z//604800,return_inverse=True)
    K=gg.max()+1;I=np.random.default_rng(20261214).integers(K,size=(2048,K));w=lambda v:np.bincount(gg,weights=v,minlength=K)[I].sum(axis=1)
    def score(p,q):
        d=(p==Y).astype(int)-(q==Y).astype(int)
        return dict(ba=float((p[Y].mean()+(~p[~Y]).mean())/2),changes=int((d!=0).sum()),good=int((d==1).sum()),bad=int((d==-1).sum()),ci95=np.quantile(.5*(w(d*Y)/w(Y)+w(d*~Y)/w(~Y)),[.025,.975]).tolist())
    out=dict(n=len(Y),baseline=score(cut,cut)['ba'],thresholds={})
    for k in (400,1600):
        _,A=emit(a[keep],k);_,B=emit(b[keep],k);_,C=emit(c[keep],k)
        m=A*B<0;mr=m&(B==C)
        bands={}
        for tag,M in (('contradiction',m),('stable_under_delay',mr)):
            steps={s:np.where(M&(v!=0),v>0,cut) for s,v in [('usdt',A),('paxg',B),('spread',r[keep])]}
            bands[tag]=dict(n=int(M.sum()),arms={s:score(q,cut) for s,q in steps.items()},
                paxg_vs_usdt=score(steps['paxg'],steps['usdt']),paxg_vs_spread=score(steps['paxg'],steps['spread']))
        out['thresholds'][str(k)]=bands
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2))
