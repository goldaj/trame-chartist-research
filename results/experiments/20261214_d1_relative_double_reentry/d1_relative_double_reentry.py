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
    Z=np.log(C/P[:,None]);scale=np.max(Z,axis=1)-np.min(Z,axis=1)
    valid=good[1:]&good[:-1]&(scale[:-1]>0)
    zz=Z[1:];bar=scale[:-1]/4
    first=np.zeros(n-1,dtype='int8');opp=first.copy()
    when=np.zeros(n-1,dtype='int16')
    for j in range(1440):
        v=zz[:,j]
        a=(first==0)&(np.abs(v)>=bar)
        c=(opp!=0)&(when==0)&(v*opp<=0)
        e=(first!=0)&(opp==0)&(v*first<=-bar)
        first[a]=np.sign(v[a]);opp[e]=-first[e];when[c]=j+1
    M=when>0
    R=Z[1:,-1]
    core=np.c_[np.sign(R),np.divide(R,scale[:-1],out=np.zeros_like(R),where=scale[:-1]>0)]
    # Match the mask, elapsed-time scale, and dimensionality. The terminal witness
    # substitutes the last observed side and fixed full-day exposure.
    mask=np.c_[core,first!=0,opp!=0,M,opp]
    X=[core,mask,np.c_[mask,when/1440,opp*M],np.c_[mask,M.astype(float),np.sign(R)*M]]
    y=C[2:,-1]>C[1:-1,-1];ok=valid[:-1]&good[2:]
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
    for k,x,f in zip(('btc','mask','reentry','terminal'),A,B):
        clf=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(x,z)
        Q[k]=clf.predict_proba(f[ui])[:,1]>.5
    def m(q,p):
        d=(q==y).astype(int)-(p==y).astype(int)
        return dict(score=float((q[y].mean()+(~q[~y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),ci95=np.quantile(.5*(w(d*y)/a+w(d*~y)/b),[.025,.975]).tolist())
    return dict(train=len(t),monitor=len(u),TWIN=m(base,base)['score'],arms={k:m(q,base) for k,q in Q.items()},reentry_vs_mask=m(Q['reentry'],Q['mask']),reentry_vs_terminal=m(Q['reentry'],Q['terminal']),
                reentries_train=int(A[1][:,-2].sum()),reentries_monitor=int(B[1][ui,-2].sum()))
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
