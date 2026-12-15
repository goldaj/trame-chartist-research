import os,sys,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
base=Path(sys.argv[1]); pred=Path(sys.argv[2])
hashes=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']

ts=[];px=[]
for yr,h in zip(range(2017,2022),hashes):
 f=base/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 x=pd.read_csv(f,usecols=['datetime_utc','close'])
 tt=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
 assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 vals=x.close.to_numpy()
 assert np.isfinite(vals).all() and (vals>0).all()
 ts.append(tt);px.append(np.log(vals))
ts=np.concatenate(ts);px=np.concatenate(px);assert np.all(np.diff(ts)>0)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];y=j['y'].astype(bool);o=t-86400
assert len(o)==1826 and np.all(o%86400==0) and np.all(np.diff(o)>0) and max(t)<1640995200
want=o[:,None]+3600*np.array([0,8,24,32])[None,:]-60
inside=(want[:,0]>=1483228800)&(want[:,-1]<1640995200)
index=np.searchsorted(ts,want).clip(0,len(ts)-1)
ok=inside&np.all(ts[index]==want,axis=1)
full=ok&(index[:,-1]-index[:,0]==1920)
q=px[index]; L,C,R=np.diff(q,axis=1).T
A=q[:,2]-q[:,0];B=q[:,3]-q[:,1]
assert np.allclose(A[ok],(L+C)[ok],rtol=0,atol=1e-14)
assert np.allclose(B[ok],(C+R)[ok],rtol=0,atol=1e-14)
d=(A>0)!=(B>0);dom=abs(C)>np.maximum(abs(L),abs(R));opp=L*R<0
assert not np.any(ok&dom&d)
yrs=o.astype('datetime64[s]').astype('datetime64[Y]')
def summary(v):
 return dict(n=int(sum(v)),disagree=int(sum(v&d)),twin_label_mismatch=int(sum(v&((A>0)!=y))),
   midnight_up=int(sum(v&(A>0))),offset_up=int(sum(v&(B>0))),zero=int(sum(v&((A==0)|(B==0)))),
   opposing_edges=int(sum(v&opp)),opposing_disagree=int(sum(v&opp&d)),dominant_core=int(sum(v&dom)))
out=dict(all_origins=len(o),in_calendar=int(sum(inside)),on_grid=summary(ok),fully_sampled=summary(full),
 by_year={str(yr):summary(ok&(yrs==np.datetime64(str(yr),'Y'))) for yr in range(2017,2022)})
print(json.dumps(out,indent=2))
