import numpy as np
from pathlib import Path
import csv,gzip,datetime as dt,hashlib,json
from valid_saturated_walk_market import branch
SH={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
    2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}

def windowing(f,year):
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[year]
    begin=int(dt.datetime(year,1,1,tzinfo=dt.timezone.utc).timestamp())
    end=int(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc).timestamp())
    M=np.full(((end-begin)//60,2),np.nan)
    with gzip.open(f,'rt') as h:
        for x in csv.DictReader(h):
            t=dt.datetime.fromisoformat(x['datetime_utc'])
            assert t.utcoffset()==dt.timedelta(0) and t.second==0 and t.year==year
            i=(int(t.timestamp())-begin)//60
            if i==len(M)-1:continue
            assert np.isnan(M[i,0]);M[i]=float(x['open']),float(x['close'])
    M=M.reshape(-1,4,360,2)[:,:,:300]
    okay=np.isfinite(M).all(axis=(1,2,3))
    days=np.flatnonzero(okay).astype('int64')*86400+begin+86400
    assert (days-3600<end).all()
    M=M[okay].reshape(-1,300,2)
    S=np.sign(np.diff(M[:,:,1],prepend=M[:,0,0,None],axis=1)).astype(int)
    W,_,E,_=branch(S,4)
    B=np.where(W>0,np.sign(E-2),0)
    N=np.sign(M[:,-1,1]-M[:,0,0]).astype(int)
    def quorum(v):
        V=v.reshape(-1,4)
        return (np.sum(V==1,axis=1)>=3).astype(int)-(np.sum(V==-1,axis=1)>=3).astype(int)
    return days,quorum(B),quorum(N)

def run():
    data=[windowing(Path(f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'),year) for year in SH]
    days,E,N=(np.concatenate(z) for z in zip(*data))
    f='daily39/private_predictions.npz'
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive']>D['prior'];y=D['y'].astype(bool)
    assert len(t)==1826 and (t%86400==0).all() and t.max()<1640995200
    m,ia,ib=np.intersect1d(t,days,return_indices=True)
    ed=np.zeros(len(y),dtype=int);nd=ed.copy()
    ed[ia]=E[ib];nd[ia]=N[ib];common=(ed!=0)&(nd!=0)
    month=t[ia].astype('datetime64[s]').astype('datetime64[M]')
    out={'all_days':len(t),'paired':len(ia),'sat_quorum':int((ed!=0).sum()),'net_quorum':int((nd!=0).sum()),
         'common':int(common.sum()),'opposed':int((common&(ed!=nd)).sum())}
    def ba(qq,yy):
        return float(np.mean([(qq[yy==side]==side).mean() for side in (False,True)]))
    out.update(local_twin=ba(p[ia],y[ia]),global_twin=ba(p,y))
    keys,idx=np.unique(month,return_inverse=True)
    rng=np.random.default_rng(20261214)
    b=rng.integers(len(keys),size=(1024,len(keys)))
    yl=y[ia]
    den=np.stack([np.bincount(idx,weights=yl==s) for s in (False,True)])
    for name,v in [('sat',ed),('net',nd),('sat_common',np.where(common,ed,0)),('net_common',np.where(common,nd,0))]:
        q=np.where(v!=0,v>0,p);h=p!=q
        delta=(q[ia]==yl).astype(int)-(p[ia]==yl).astype(int)
        sums=np.stack([np.bincount(idx,weights=delta*(yl==s)) for s in (False,True)])
        boot=.5*(sums[:,b].sum(axis=-1)/den[:,b].sum(axis=-1)).sum(axis=0)
        out[name]=dict(local=ba(q[ia],yl),global_score=ba(q,y),repairs=int((h&(q==y)).sum()),
                       harms=int((h&(q!=y)).sum()),delta_ci=np.quantile(boot,[.025,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
