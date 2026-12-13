"""Load two pinned replays without executing their main entrypoints. Aggregate only."""
from pathlib import Path
import math,json,sys,hashlib,runpy
import numpy as np
def main(older,older_hash,newer,newer_hash,feed,ref):
    for p,s in ((older,older_hash),(newer,newer_hash)):
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
    a,b=(runpy.run_path(p) for p in (older,newer))
    raw=Path(older).read_text()
    assert raw.count("    return market")==1
    raw=raw.replace("    market={}","    market={}; volatil={}",1)
    raw=raw.replace("        market[t]=seq","        market[t]=seq; volatil[t]=float(abs(xx[-1])/scales[-1])",1)
    raw=raw.replace("    return market","    return market,volatil",1)
    ns=dict(__name__="clock_control")
    exec(compile(raw,"clock_control.py","exec"),ns)
    A,V=ns["read_market"](feed);B=b["read_market"](feed)
    a["verify"](ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as g:
        k=(g["t"]>=a["B"])&(g["t"]<a["E"])
        t,y,p,c=(g[x][k] for x in ("t","y","prior","cut"))
    assert len(t)==8760
    M=np.zeros((len(t),2),bool); G=np.zeros((len(t),2),bool); vol=np.full(len(t),np.nan)
    for i,T in enumerate(t):
        v=[A.get(T-j*3600) for j in (3,2,1)]
        if all(x is not None for x in v):G[i,0]=1;M[i,0]=a["parse"](v)[1]==3
        v=[B.get(T-j*3600) for j in (2,1)]
        if all(x is not None and all(x) for x in v):G[i,1]=1;M[i,1]=b["parse"](v)[1]==3
        vol[i]=V.get(T-3600,np.nan)
    W=((c>p)!=(y==1)); y=y.astype(int)
    wt=.5/np.bincount(y)[y]
    base=float(wt[~W].sum())
    assert M.sum(axis=0).tolist()==[517,724]
    assert M[W].sum(axis=0).tolist()==[235,331]
    obs=G.all(axis=1)&np.isfinite(vol)
    month=np.unique(t.astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    hr=((t-3600)//3600)%24
    conf=np.searchsorted([.03,.08],np.abs(c-p),side="right")
    volbin=np.searchsorted([.5,2],vol,side="right")
    strata=((month*24+hr)*3+conf)*3+volbin
    rng=np.random.default_rng(20211213)
    out={"n":len(t),"common":int(obs.sum()),"arms":{}}
    for key,m0 in zip(("three","four","union"),(M[:,0],M[:,1],M.any(axis=1))):
        m=m0&obs; n=int(m.sum()); err=int(sum(m&W))
        pp=np.zeros(999,int)
        for group in np.unique(strata[m]):
            pool=W[obs&(strata==group)]
            hits=int(pool.sum())
            nn=int((m&(strata==group)).sum())
            pp+=rng.hypergeometric(hits,len(pool)-hits,nn,999)
        out["arms"][key]=dict(n=n,lost=int((m0&~obs).sum()),err=err,risk=err/n,
                    control_mean=float(pp.mean()/n),control_ci=(np.quantile(pp,[.025,.975])/n).tolist(),
                    control_ge=int(sum(pp>=err)),perfect=base+float(wt[m&W].sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
