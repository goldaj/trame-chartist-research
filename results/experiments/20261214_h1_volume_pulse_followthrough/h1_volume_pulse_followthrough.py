from pathlib import Path
import numpy as np
from collections import Counter
import sys,hashlib,gzip,json,csv,datetime as dt
SH={2016:'c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def load(p,year):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SH[year]
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,3),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close']),float(x['volume'])
    A=A.reshape(-1,60,3);good=np.isfinite(A).all(axis=(1,2))
    t=np.flatnonzero(good)+(int(epoch.timestamp())//3600)
    B=A[good];assert np.all(B[:,:,:2]>0) and np.all(B[:,:,2]>=0)
    return t,B
from sklearn.linear_model import LogisticRegression
def build(p,year):
    t,P=load(p,year);close=P[:,-1,1]
    R=np.log(P[:,:,1]/P[:,:,0]);V=P[:,:,2]
    base=np.log(close/P[:,0,0]);scale=np.ptp(np.log(P[:,:,1]/P[:,0,0,None]),axis=1)
    core=np.c_[base*100,scale*100,np.sign(base)]
    W=np.lib.stride_tricks.sliding_window_view(V,15,axis=1)
    S=np.sign(R[:,15:59]);M=(V[:,15:59]>2*np.median(W[:,:44,:],axis=2))&(S!=0)
    count=M.sum(axis=1);den=np.maximum(count,1)
    aux=np.c_[core,count/44,(M*S).sum(axis=1)/den]
    def features(shift):
        sb=np.sign(R[:,15+shift:59+shift])
        confirm=(sb==S)&M
        informative=(sb!=0)&M
        polarity=((2*confirm-informative)*S).sum(axis=1)/den
        return np.c_[aux,polarity,(confirm.sum(axis=1))/den]
    X=[core,aux,features(1),features(-1)]
    keep=np.diff(t)==1
    return (t[1:][keep]+1)*3600,[a[:-1][keep] for a in X],(count>0)[:-1][keep],(close[1:]>close[:-1])[keep]
def run(p,q,pred):
    a,X,m,yy=build(p,2016);b,Z,M,y0=build(q,2021)
    assert hashlib.sha256(pred.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(pred,allow_pickle=False) as g:
        t=g['t'];assert t.max()<1640995200 and np.all(np.diff(t)>0)
        bi=np.flatnonzero(np.isin(b,t));gi=np.searchsorted(t,b[bi]);assert np.array_equal(t[gi],b[bi])
        y=g['y'][gi].astype(bool);cut=g['cut'][gi]>g['prior'][gi];assert np.array_equal(y,y0[bi])
    wb=np.unique(b[bi]//604800,return_inverse=True)[1];K=wb.max()+1
    ix=np.random.default_rng(20261214).integers(K,size=(2048,K));w=lambda v:np.bincount(wb,weights=v,minlength=K)[ix].sum(axis=1)
    mask=M[bi];Q={}
    for k,x,z in zip(('price','volume','post','pre'),X,Z):
        l=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(x[m],yy[m])
        P=cut.copy();P[mask]=l.predict_proba(z[bi][mask])[:,1]>.5
        Q[k]=P
    def result(q,r):
        delta=(q==y).astype(int)-(r==y).astype(int)
        return dict(score=float((q[y].mean()+(~q[~y]).mean())/2),
            changes=int(np.count_nonzero(q!=r)),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()),
            ci95=np.quantile(.5*(w(delta*y)/w(y)+w(delta*~y)/w(~y)),[.025,.975]).tolist())
    return dict(train=len(a),train_active=int(m.sum()),monitor=len(gi),active=int(mask.sum()),CUT=result(cut,cut)['score'],arms={k:result(v,cut) for k,v in Q.items()},
            post_vs_pre=result(Q['post'],Q['pre']),post_vs_volume=result(Q['post'],Q['volume']))
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
