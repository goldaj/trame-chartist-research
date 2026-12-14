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
H=4
def emit(s,i):
    return (i,1 if s>0 else -1) if abs(s)>=H else None

def analyze(word):
    x=y=0
    pending={0}
    outcomes=set()
    a=b=lo=hi=0
    fixed=atomic=None
    certificate=None
    undecidable=False
    for i,(dx,dy) in enumerate(word,1):
        m=x*dy-y*dx
        q=dx*dy
        next_states={s+m+r for s in pending for r in (-q,q)}
        pending=set()
        for v in next_states:
            hit=emit(v,i)
            if hit is None:pending.add(v)
            else:outcomes.add(hit)
        a+=m+q;b+=m
        fixed=fixed or emit(a,i)
        atomic=atomic or emit(b,i)
        lo+=m-abs(q);hi+=m+abs(q)
        if certificate is None and not undecidable:
            if lo>=H:certificate=(i,1)
            elif hi<=-H:certificate=(i,-1)
            elif lo<=-H or hi>=H:undecidable=True
        x+=dx;y+=dy
    if pending:outcomes.add(None)
    assert outcomes and fixed in outcomes
    exp=next(iter(outcomes)) if len(outcomes)==1 else None
    assert certificate==exp and undecidable==(len(outcomes)>1)
    return outcomes,fixed,atomic

def validate():
    z=((1,0),(1,0),(1,0),(1,0),(1,1),(1,0))
    assert analyze(z)[0]=={None,(5,1)}
    z=((1,0),(1,0),(0,1),(0,1))
    v=analyze(z)
    assert v==({(4,1)},(4,1),(4,1))

def run(ref,dirs):
    validate()
    A=load("BTCUSDT",dirs); B=load("ETHUSDT",dirs)
    S=set(A)&set(B)
    E=np.array([u for u in sorted(S) if all(u-d*3600 in S for d in range(7))],dtype=np.int64)
    assert np.all(np.diff(E)>0)
    X=np.log(np.asarray([[[g[t-d*3600] for d in range(6,-1,-1)] for t in E] for g in (A,B)]))*1e4
    R=np.diff(X,axis=2)
    assert np.isfinite(R).all()
    Z=np.where(np.abs(R)>10,np.sign(R),0).astype(int).transpose(1,2,0)
    C=[];T=[];U=[];NA=[];AT=[]
    for z in Z:
        out,_,atomic=analyze(z.tolist())
        cert=next(iter(out)) if len(out)==1 else None
        U.append(len(out)>1)
        C.append(cert[1] if cert else 0)
        T.append(cert[0] if cert else 0)
        NA.append(atomic[1] if atomic else 0)
        AT.append(atomic[0] if atomic else 0)
    C,T,U,NA,AT=map(np.asarray,(C,T,U,NA,AT))
    assert np.all(T[C!=0]==AT[C!=0]) and np.all(C[C!=0]==NA[C!=0])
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
    cert=C[j]!=0
    return dict(n=len(i),local_cut=cut,global_cut=glob,uncertain=int(U[j].sum()),
          atomic_inside_uncertain=int((U[j]&(NA[j]!=0)).sum()),
          certified=assess(cert,C[j]),atomic=assess(NA[j]!=0,NA[j]),atomic_same=assess(cert,NA[j]),
          btc_last=assess(cert,np.sign(R[0,j,-1])))

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
