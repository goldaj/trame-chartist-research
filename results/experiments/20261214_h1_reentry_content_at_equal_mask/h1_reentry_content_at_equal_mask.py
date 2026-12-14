from pathlib import Path
import numpy as np
from collections import Counter
import sys,hashlib,gzip,json,csv,datetime as dt
SH={2016:'c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def load(p,year):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SH[year]
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,2),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close'])
    A=A.reshape(-1,60,2);good=np.isfinite(A).all(axis=(1,2))
    t=np.flatnonzero(good)+(int(epoch.timestamp())//3600)
    B=A[good];assert np.all(B>0)
    return t,np.log(B[:,:,1]/B[:,0,0,None])*1e4,B[:,-1,1]
def emit(P,b,step):
    state=np.zeros(len(P),dtype='int8');when=np.zeros(len(P),dtype='int8')
    for j in range(step-1,60,step):
        v=P[:,j];prev=state.copy()
        first=(prev==0)&(np.abs(v)>=b)
        opp=(np.abs(prev)==1)&(v*prev<=-b)
        close=(np.abs(prev)==2)&(v*prev>=0)
        state[first]=np.sign(v[first])
        state[opp]*=2
        state[close]=3*np.sign(prev[close])
        when[close]=j+1
    return state,when
from sklearn.linear_model import LogisticRegression
def build(p,year):
    t,P,close=load(p,year)
    S,W=emit(P,10,1)
    peak=np.argmax(P,axis=1);trough=np.argmin(P,axis=1)
    core=np.c_[P[:,-1]/100,np.sign(P[:,-1]),np.ptp(P,axis=1)/100]
    X=[core,np.c_[core,-np.sign(S),W/60],np.c_[core,np.sign(peak-trough),(np.maximum(peak,trough)+1)/60]]
    mask=W>0
    keep=np.diff(t)==1
    return (t[1:][keep]+1)*3600,[a[:-1][keep] for a in X],mask[:-1][keep],(close[1:]>close[:-1])[keep]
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
    for k,x,z in zip(('price','reentry','last_extreme'),X,Z):
        l=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(x[m],yy[m])
        P=cut.copy();P[mask]=l.predict_proba(z[bi][mask])[:,1]>.5
        Q[k]=P
    def result(q,r):
        delta=(q==y).astype(int)-(r==y).astype(int)
        return dict(score=float((q[y].mean()+(~q[~y]).mean())/2),
            changes=int(np.count_nonzero(q!=r)),repairs=int((delta==1).sum()),harms=int((delta==-1).sum()),
            ci95=np.quantile(.5*(w(delta*y)/w(y)+w(delta*~y)/w(~y)),[.025,.975]).tolist())
    return dict(train=len(a),train_active=int(m.sum()),monitor=len(gi),active=int(mask.sum()),CUT=result(cut,cut)['score'],arms={k:result(v,cut) for k,v in Q.items()},
            reentry_vs_extreme=result(Q['reentry'],Q['last_extreme']),reentry_vs_price=result(Q['reentry'],Q['price']))
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
