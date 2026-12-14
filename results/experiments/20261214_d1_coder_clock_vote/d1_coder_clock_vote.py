from valid_two_barrier_reentry_market import load,SH
from d1_flat_trade_state_transfer import SH as full_SH
from pathlib import Path
import numpy as np,hashlib,json
def coders(P):
    S=np.where(np.diff(P[:,4::5],prepend=0,axis=1)>0,1,-1)
    n=len(S);e=np.zeros(n,dtype=int);c=e.copy();v=e.copy()
    for i in range(2,12):
        a,b,d=S[:,i-2],S[:,i-1],S[:,i]
        m=a!=b;c+=m;e+=np.where(m,np.where(b==d,1,-1),0)
        close=(v==0)&(c>=4)&(np.abs(e)>=2)
        v[close]=np.sign(e[close])
    return np.stack([np.where(v==0,0,np.where(v>0,S[:,-1],S[:,-2])),
                     np.where(v!=0,S[:,-1],0),np.where(v!=0,S[:,-2],0)],axis=1)
def run():
    SH.update({2020:full_SH[2020]})
    seq={}
    for year in (2020,2021):
        times,P=load(Path(f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'),year)
        seq.update({int(t)+1:a for t,a in zip(times,coders(P))})
    f=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive']>D['prior'];y=D['y'].astype(bool)
    assert len(t)==1826 and (t%86400==0).all() and t.max()+86400<1640995200
    i=[];v=[];n_hours=0
    for j,k in enumerate(t//3600):
        mat=[seq.get(int(s)) for s in range(k-23,k)]
        if any(x is None for x in mat):continue
        X=np.array(mat)
        v.append(np.sign(X.sum(axis=0)));i.append(j);n_hours+=int((X[:,0]!=0).sum())
    Y=y[i];Q=p[i];ok=Q==Y;V=np.array(v);mask=V[:,0]!=0
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)];wg=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[ok].sum());gl=float(wg[p==y].sum())
    _,g=np.unique(t[i].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def compare(x,y0):
        d=x.astype(int)-y0.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist()
    out=dict(n=len(i),local_twin=base,twin=gl,emitting_hours=n_hours,mask=int(mask.sum()))
    for k,name in enumerate(('adaptive','lag1','lag2')):
        hit=np.where(mask&(V[:,k]!=0),V[:,k]>0,Q)==Y;d=hit.astype(int)-ok.astype(int)
        if k==0:adapt=hit
        out[name]=dict(local=base+float(w@d),gl=gl+float(wg[i]@d),repair=int((d>0).sum()),harm=int((d<0).sum()),
                       ci_vs_twin=compare(hit,ok),changed_vs_adaptive=int((hit!=adapt).sum()))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
