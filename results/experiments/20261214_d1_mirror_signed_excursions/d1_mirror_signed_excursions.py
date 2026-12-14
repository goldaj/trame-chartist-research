from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
import sys,hashlib,gzip,json,csv,datetime as dt
SHAS=('c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
def load(p,year):
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,2),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close'])
    A=A.reshape(n,1440,2);good=np.isfinite(A).all(axis=(1,2))
    C=A[:,:,1];P=A[:,0,0];assert np.all(C[good]>0)
    Z=np.log(C/P[:,None]);scale=np.maximum(1e-10,np.maximum(np.max(Z,axis=1),0)-np.minimum(np.min(Z,axis=1),0));R=Z[:,-1]/scale
    L=np.log(C.reshape(n,2,720)/A[:,::720,0][:,:,None])/scale[:,None,None]
    H=np.stack([L[:,:,-1],np.maximum(0,L.max(axis=2)),np.minimum(0,L.min(axis=2))],axis=2)
    order=np.argsort(H[:,:,0],axis=1,kind='stable')
    b=np.c_[np.sign(R),R]
    pack=lambda a:np.c_[b,a.reshape(n,-1)]
    X=[b,pack(H),pack(H[np.arange(n)[:,None],order]),pack(H[:,::-1,:])]
    y=C[1:,-1]>C[:-1,-1];ok=good[:-1]&good[1:]
    return int(epoch.timestamp())+(np.arange(n-1)[ok]+2)*86400,[x[:-1][ok] for x in X],y[ok]
def run(files):
    assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in files]==list(SHAS)
    t,A,z=load(files[0],2016);u,B,y0=load(files[1],2021)
    with np.load(files[2],allow_pickle=False) as g:
        gi,ui=np.nonzero(g['t'][:,None]==u[None,:]);y=g['y'][gi].astype(bool)
        base=(g['additive'][gi]>g['prior'][gi]);assert np.array_equal(y,y0[ui])
    u=u[ui];_,inv=np.unique((u+3*86400)//604800,return_inverse=True)
    j=inv.max()+1;ix=np.random.default_rng(20261214).integers(j,size=(4096,j))
    w=lambda v:np.bincount(inv,weights=v,minlength=j)[ix].sum(axis=1)
    a,b=w(y),w(~y);assert np.all(a>0)&np.all(b>0)
    Q={}
    for k,x,f in zip(('btc','order','sorted','mirror'),A,B):
        clf=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(x,z) if k!='mirror' else order_model
        if k=='mirror': # Same fitted order model, only flip the two halves at inference.
            clf=order_model
        if k=='order':order_model=clf
        Q[k]=clf.predict_proba(f[ui])[:,1]>.5
    def m(q,p):
        d=(q==y).astype(int)-(p==y).astype(int)
        return dict(score=float((q[y].mean()+(~q[~y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),ci95=np.quantile(.5*(w(d*y)/a+w(d*~y)/b),[.025,.975]).tolist())
    return dict(train=len(t),monitor=len(u),TWIN=m(base,base)['score'],arms={k:m(q,base) for k,q in Q.items()},order_vs_sorted=m(Q['order'],Q['sorted']),order_vs_mirror=m(Q['order'],Q['mirror']))
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
