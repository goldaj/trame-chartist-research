from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
import sys,hashlib,gzip,json,csv,datetime as dt
SHAS=('c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
def load(p,year):
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,3),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close']),float(x['volume'])
    A=A.reshape(n,1440,3);good=np.isfinite(A).all(axis=(1,2))
    C=A[:,:,1];P=A[:,0,0];V=A[:,:,2];assert np.all(C[good]>0) and np.all(V[good]>=0)
    vr=V.reshape(n,2,720).sum(axis=2)
    good&=(vr>0).all(axis=1)
    anchor=np.divide((C*V).sum(axis=1),V.sum(axis=1),out=np.full(n,np.nan),where=V.sum(axis=1)>0)
    rr=np.log(C/C[:,[0]])
    scale=np.maximum(1e-10,np.ptp(rr,axis=1))
    R=np.log(C[:,-1]/P)
    sides=np.sign(C[1:,:]-anchor[:-1,None]);O=sides.mean(axis=1)
    vol=(V[1:]*sides).sum(axis=1)/np.where(V[1:].sum(axis=1)>0,V[1:].sum(axis=1),1)
    vo=(sides*V[1:]).reshape(n-1,2,720).sum(axis=2)/np.where(vr[1:]>0,vr[1:],1)
    ot=sides.reshape(n-1,2,720).mean(axis=2)
    contrast=(vo-ot)[:,1]-(vo-ot)[:,0]
    core=np.c_[np.sign(R[1:]),R[1:]/scale[:-1]]
    B=np.c_[core,sides[:,-1]]
    X=[core,B,np.c_[B,O],np.c_[B,vol],np.c_[B,vol-O],np.c_[B,contrast]]
    y=C[2:,-1]>C[1:-1,-1];ok=good[:-2]&good[1:-1]&good[2:]
    return int(epoch.timestamp())+(np.arange(n-2)[ok]+3)*86400,[x[:-1][ok] for x in X],y[ok]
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
    for k,x,f in zip(('btc','terminal','time','volume','difference','split'),A,B):
        clf=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(x,z)
        Q[k]=clf.predict_proba(f[ui])[:,1]>.5
    def m(q,p):
        d=(q==y).astype(int)-(p==y).astype(int)
        return dict(score=float((q[y].mean()+(~q[~y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),ci95=np.quantile(.5*(w(d*y)/a+w(d*~y)/b),[.025,.975]).tolist())
    return dict(train=len(t),monitor=len(u),TWIN=m(base,base)['score'],arms={k:m(q,base) for k,q in Q.items()},diff_vs_terminal=m(Q['difference'],Q['terminal']),split_vs_terminal=m(Q['split'],Q['terminal']),volume_vs_time=m(Q['volume'],Q['time']))
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
