from valid_gold_numeraire_area import load
from pathlib import Path
import numpy as np,sys,json,hashlib
def run(ref,dirs):
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref) as f:
        t=f['t'].astype('int64')-3600;p=f['cut']>f['prior'];y=f['y'].astype(bool)
    assert t.max()+3600<1640995200 and len(t)==43800
    L=[load(k,dirs) for k in ('BTCUSDT','PAXGUSDT')]
    T=set(L[0])&set(L[1])
    i=[j for j,k in enumerate(t) if k>=1609459200 and all(k-h*3600 in T for h in range(1,10))]
    W=t[i]
    P=np.array([[[g[k-h*3600] for h in range(9,0,-1)] for k in W] for g in L])
    R=np.diff(P,axis=2);X,Y=(R>0).astype(int);n=len(W)
    s=np.zeros(n,dtype=int);r=s.copy()
    for h in range(5,9):
        x,y1=X[:,:h],Y[:,:h];m=h-1
        f=x[:,:-1];g=y1[:,1:];j=x[:,1:];k=y1[:,:-1]
        A=(f*g-j*k).sum(axis=1)
        E=f.sum(axis=1)*g.sum(axis=1)-j.sum(axis=1)*k.sum(axis=1)
        D=m*A-E
        u=(s==0)&(np.abs(D)>=m);v=(r==0)&(np.abs(A)>0)
        s[u]=np.sign(D[u]);r[v]=np.sign(A[v])
    mask=s*r<0
    a,b=np.sign(R[:,:,-1]);Q=p[i];Y0=y[i];err=Q!=Y0
    wg=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y0.astype(int))[Y0.astype(int)]
    local=float(w[~err].sum());gl=float(wg[p==y].sum())
    g=np.unique(W//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y0==v)) for v in (False,True)])
    take=np.random.default_rng(20261214).integers(den.shape[1],size=(1024,den.shape[1]))
    def score(signal):
        q=np.where(mask&(signal!=0),signal>0,Q)
        d=(q==Y0).astype(int)-(Q==Y0).astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y0==v)) for v in (False,True)])
        boot=.5*(sums[:,take].sum(axis=-1)/den[:,take].sum(axis=-1)).sum(axis=0)
        return dict(local=local+float(w@d),gl=gl+float(wg[i]@d),repair=int((d>0).sum()),harm=int((d<0).sum()),
                    ci=np.quantile(boot,[.025,.975]).tolist())
    return dict(n=n,mask=int(mask.sum()),local_cut=local,global_cut=gl,local_perfect=local+float(w[mask&err].sum()),
                practical=dict(det=score(np.where(s>0,a,b)),area=score(np.where(r>0,a,b)),btc=score(a),paxg=score(b)))
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),list(map(Path,sys.argv[2:]))),indent=2))
