from valid_two_barrier_reentry_market import load
from pathlib import Path
import numpy as np,hashlib,json
def run():
    T,P=load(Path('input/BTCUSD_bitstamp_1min_2021.csv.gz'),2021)
    f=Path('exotic54/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as D:
        t=D['t'].astype('int64')-3600;p=D['cut']>D['prior'];y=D['y'].astype(bool)
    Z,i,j=np.intersect1d(t,(T+2)*3600,return_indices=True)
    assert len(t)==43800 and Z.max()+3600<1640995200
    P=P[j]; S=np.where(np.diff(P[:,4::5],prepend=0,axis=1)>0,1,-1)
    contest=np.zeros(len(S),dtype=int);stock=contest.copy();choice=contest.copy()
    for k in range(2,10):
        a,b,c=S[:,k-2],S[:,k-1],S[:,k];m=a!=b
        contest+=m;stock+=np.where(m,np.where(b==c,1,-1),0)
        q=(choice==0)&(contest>=4)&(np.abs(stock)>=2);choice[q]=np.sign(stock[q])
    A,B=S[:,-1],S[:,-2]
    mask=(choice!=0)&(A!=B);Y=y[i];Q=p[i];ok=Q==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)];w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w[ok].sum());gl=float(ww[p==y].sum())
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    out=dict(n=len(i),n_decisions=int((choice!=0).sum()),mask=int(mask.sum()),local_cut=base,global_cut=gl,
             global_oracle=gl+float(ww[i][mask&~ok].sum()))
    for name,v in [('chooser',np.where(choice>0,A,B)),('lag1',A),('lag2',B),('hour_return',np.sign(P[:,-1]))]:
        hit=np.where(mask&(v!=0),v>0,Q)==Y;d=hit.astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        out[name]=dict(local=base+float(w@d),gl=gl+float(ww[i]@d),repairs=int((d>0).sum()),harms=int((d<0).sum()),
                       ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
