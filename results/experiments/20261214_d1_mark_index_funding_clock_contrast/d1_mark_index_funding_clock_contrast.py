from datetime import datetime,timezone
from pathlib import Path
import numpy as np,zipfile,io,csv,hashlib,sys,json
def dt(m):return int(datetime(2021+(m==13),1 if m==13 else m,1,tzinfo=timezone.utc).timestamp())
def load(key,root,pins):
    Z={}
    for m in range(1,13):
        f=root/f'{key}-2021-{m:02}.zip'; expected=pins[f.stem]
        digest=hashlib.sha256(f.read_bytes()).hexdigest()
        assert digest==expected['sha256']==Path(str(f)+'.CHECKSUM').read_text().split()[0]
        with zipfile.ZipFile(f) as z,io.TextIOWrapper(z.open(f'BTCUSDT-1h-2021-{m:02}.csv')) as h:
            n=0
            for q in csv.reader(h):
                if q[0]=='open_time':continue
                x=int(q[0]);n+=1
                assert dt(m)<=x//1000<dt(m+1) and x%3600000==0
                t=x//1000+3600
                if t>=dt(13) or int(q[6])!=x+3599999:continue
                assert t not in Z
                Z[t]=float(q[4])
            assert n==expected['rows']
    assert len(Z)>0 and min(Z.values())>0
    return Z
def vote(a,b):
    return int(np.sum((a*b<0)&(np.abs(b-a)>=2)&(b>0))>=2)-int(np.sum((a*b<0)&(np.abs(b-a)>=2)&(b<0))>=2)
def run(ref,dirs):
    root=dirs[0]
    pins={r['key']:r for r in json.loads((root/'perpdistance-pins-2021.json').read_text())}
    A=load('markPriceKlines',root,pins); B=load('indexPriceKlines',root,pins)
    S=A.keys()&B.keys()
    Q={t:np.log(A[t]/B[t])*1e4 for t in S}
    assert vote(np.array([2.,-3.,-4.]),np.array([3.,2.,3.]))==1
    assert vote(np.array([2.,-3.,-.3]),np.array([3.,2.,.3]))==0
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(26))],dtype=np.int64)
    def pick(u,lag):
        H=u-23*3600+(lag+np.array([0,8,16]))*3600
        assert np.all(H+7200<=u)
        before=np.array([(Q[h-7200]+Q[h-3600])/2 for h in H])
        after=np.array([(Q[h+3600]+Q[h+7200])/2 for h in H])
        return vote(before,after)
    U=np.array([[pick(u,h) for h in (0,2,4)] for u in E])
    P=np.array([np.sign(B[u]-B[u-3600]) for u in E])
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
    m=U[j,0]!=0
    return dict(n=len(i),local_twin=B,global_twin=glob,
         primary=assess(m,U[j,0]),plus2=assess(U[j,1]!=0,U[j,1]),
         plus4=assess(U[j,2]!=0,U[j,2]),last_index=assess(m,P[j]),overlap2=int((m&(U[j,1]!=0)).sum()),
         overlap4=int((m&(U[j,2]!=0)).sum()))
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
