from valid_binary_arrow_market import lookup
from valid_two_barrier_reentry_market import load
from d1_saturated_walk_quorum import SH
import valid_two_barrier_reentry_market as reader
from pathlib import Path
import numpy as np,json,hashlib
def run():
    C,_,_=lookup();nodes={}
    reader.SH.update(SH)
    for yr in (2020,2021):
        t,P=load(Path(f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz'),yr)
        X=np.diff(P[:,4::5],prepend=0,axis=1)
        ix=(X>0).astype(int)@(1<<np.arange(11,-1,-1))
        nodes.update({int(a):(int(b),float(c)) for a,b,c in zip(t,C[ix,1],P[:,-1])})
    f=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive']>D['prior'];y=D['y'].astype(bool)
    assert np.all(t%86400==0) and len(t)==1826 and t.max()<1640995200
    i=[];v=[]
    for j,key in enumerate(t//3600):
        seq=[nodes.get(key-q) for q in range(24,1,-1)]
        if None in seq:continue
        X,Z=np.array(seq).T;i.append(j)
        v.append([np.sign(X.sum()),np.sign(Z[X!=0].sum()),np.sign(Z.sum()),(X!=0).sum()])
    Y=y[i];Q=p[i];err=Q!=Y
    w0=.5/np.bincount(y.astype(int))[y.astype(int)];w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w[~err].sum());full=float(w0[p==y].sum());v=np.array(v)
    mask=v[:,0]!=0
    _,g=np.unique(t[i].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    rep=np.random.default_rng(20261214).integers(g.max()+1,size=(1024,g.max()+1))
    wdays=np.stack([np.bincount(g,weights=(Y==q)) for q in (False,True)])
    out=dict(n=len(i),local_twin=base,global_twin=full,any_emit=int((v[:,3]>0).sum()),n_mask=int(mask.sum()),
             repairs_possible=int((mask&err).sum()),oracle_global=full+float(w0[i][mask&err].sum()))
    for k,name in enumerate(('motif','same_hours','all_hours')):
        new=np.where(mask&(v[:,k]!=0),v[:,k]>0,Q)
        d=(new==Y).astype(int)-(Q==Y).astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==q)) for q in (False,True)])
        boot=.5*(sums[:,rep].sum(axis=-1)/wdays[:,rep].sum(axis=-1)).sum(axis=0)
        out[name]=dict(local=base+float(w@d),gl=full+float(w0[i]@d),repairs=int((d>0).sum()),
                       harms=int((d<0).sum()),ci=np.quantile(boot,[.025,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
