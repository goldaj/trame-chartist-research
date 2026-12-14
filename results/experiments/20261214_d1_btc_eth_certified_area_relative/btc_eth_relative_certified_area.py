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
    E=np.array([u for u in sorted(S) if (u+3600)%86400==0 and all(u-d*3600 in S for d in range(19))],dtype=np.int64)
    assert np.all(np.diff(E)>0)
    X=np.log(np.asarray([[[g[t-d*10800] for d in range(6,-1,-1)] for t in E] for g in (A,B)]))*1e4
    R=np.diff(X,axis=2)
    assert np.isfinite(R).all()
    def arm(R):
        Z=np.where(np.abs(R)>30,np.sign(R),0).astype(int).transpose(1,2,0)
        C=[];U=[];NA=[]
        for z in Z:
            out,_,atomic=analyze(z.tolist())
            u=len(out)>1
            cert=next(iter(out)) if not u else None
            U.append(u);C.append(cert[1] if cert else 0);NA.append(atomic[1] if atomic else 0)
        return list(map(np.asarray,(C,U,NA)))
    D,U,A1=arm(R)
    V,W,A2=arm(np.stack([R[0],R[1]-R[0]]))
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        z=g['t'];assert len(z)==1826 and z.max()<dt(13) and np.all(z%86400==0) and np.all(np.diff(z)>0)
        t,i,j=np.intersect1d(z,E+86400+3600,return_indices=True)
        assert np.all(t-86400-E[j]==3600)
        yy=g['y'].astype(bool); p=g['additive']>g['prior']
    Y=yy[i]; base=p[i];ok=base==Y
    ww=.5/np.bincount(yy.astype(int),minlength=2)[yy.astype(int)]
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    baseline=float(w@ok); glob=float(ww@(p==yy))
    g=np.unique((t-86400).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==v)) for v in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        pred=np.where(m&(v!=0),v>0,base)
        d=(pred==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==b)) for b in (False,True)])
        return dict(n=int(m.sum()),mask_errors=int((m&~ok).sum()),
            oracle=glob+float(ww[i]@(m&~ok)),ba=baseline+float(w@d),gl=glob+float(ww[i]@d),
            repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    raw=D[j]!=0
    rel=V[j]!=0
    both=raw&rel
    out=dict(n=len(i),local_twin=baseline,global_twin=glob,
         ambiguous_raw=int(U[j].sum()),ambiguous_relative=int(W[j].sum()),overlap=int(both.sum()),
         raw=assess(raw,D[j]),relative=assess(rel,V[j]),
         raw_atomic=assess(A1[j]!=0,A1[j]),relative_atomic=assess(A2[j]!=0,A2[j]))
    if both.any():
        out["same"]={"raw":assess(both,D[j]),"relative":assess(both,V[j]),
                    "btc":assess(both,np.sign(R[0,j,-1]))}
    return out

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2,allow_nan=False))
