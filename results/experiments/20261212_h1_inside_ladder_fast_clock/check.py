from pathlib import Path
from hashlib import sha256
import pandas as pd
import numpy as np
from inside_input import encode
from clock_guard import audit
from order_helper import ba,ci
H=3600
D=86400
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
HASHES=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
def get():
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(t<stamp(2022))
    ts=stamp(2017)
    a=np.full(((stamp(2022)-ts)//60,5),np.nan)
    cols=['open','high','low','close','volume']
    for yr,h in zip(range(2017,2022),HASHES):
        f=Path('input')/f'BTCUSD_bitstamp_1min_{yr}.csv.gz'
        assert sha256(f.read_bytes()).hexdigest()==h
        x=pd.read_csv(f,usecols=['datetime_utc',*cols])
        tt=pd.to_datetime(x.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert np.all((tt>=stamp(yr))&(tt<stamp(yr+1))&(tt%60==0)) and np.all(np.diff(tt)>0)
        a[(tt-ts)//60]=x[cols].to_numpy()
    return t,y,q,pr,a
def collect(a,t,size,age):
    end=t[:,None]-H-age-60*size*np.arange(4,-1,-1)
    audit(t,end,1)
    ii=(end-stamp(2017))//60
    ix=ii[:,:,None]-np.arange(size,0,-1)
    ok=(ix>=0).all((1,2))
    z=a[np.maximum(ix,0)]
    ok&=np.isfinite(z).all((1,2,3))
    z[~ok]=0
    bars=np.stack((z[:,:,0,0],z[:,:,:,1].max(2),z[:,:,:,2].min(2),z[:,:,-1,3],z[:,:,:,4].sum(2)),2)
    d,b=encode(bars)
    return d,b[0],ok
def run():
    t,y,q,pr,a=get()
    modes=[('60m_old',60,3600),('12m_old',12,3600),('12m_fresh',12,720)]
    arms=[collect(a,t,s,b) for _,s,b in modes]
    ok=np.logical_and.reduce([k for _,_,k in arms])
    ev=t>=stamp(2018)
    for i,(_,s,b) in enumerate(modes):
        j=np.flatnonzero(ev&ok)[:25]
        affected=(t[j]-H-stamp(2017))//60-1
        for k,pos in zip(j,affected):
            old=a[pos,1];a[pos,1]*=10
            _,p,_=collect(a,t[k:k+1],s,b)
            a[pos,1]=old
            np.testing.assert_array_equal(p[0],arms[i][1][k])
    ye=y[ev];ref=(q[ev]>=pr[ev])==ye
    print('CUT',ba(ye,ref),'n',ev.sum(),'common',sum(ev&ok))
    for (n,_,_), (d,x,_) in zip(modes,arms):
        active=ok&(d>0);out=q.copy()
        for year in range(2018,2022):
            lo=stamp(year);hi=stamp(year+1)
            tr=(t<lo-20*D)&active;te=(lo<=t)&(t<hi)&active
            u=x[tr].mean(0);sd=np.maximum(x[tr].std(0),1e-8)
            A=(x[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(2),A.T@(y[tr]-q[tr])/len(A))
            out[te]=np.clip(q[te]+.25*((x[te]-u)/sd)@b,0,1)
        p=out[ev];hit=(p>=pr[ev])==ye;z=hit.astype(int)-ref
        print(n,int(sum(active&ev)),ba(ye,hit),float(np.mean((p-ye)**2)),int(sum(z==1)),int(sum(z==-1)),ci(ye,z,t[ev]))
if __name__=='__main__':run()
