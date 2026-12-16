import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd

base=pathlib.Path(sys.argv[1])
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
F=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
f=base/'daily39/private_predictions.npz'
assert sha(f.read_bytes())=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f,allow_pickle=False) as d:t,y,q,p=[d[z] for z in ('t','y','additive','prior')]
y=y.astype(bool); start=stamp(2017);end=stamp(2022)
assert len(t)==1826 and np.all((t>=start)&(t<end)) and np.all(np.diff(t)>0)
cl=np.full((end-start)//60,np.nan)
for year,h in zip(range(2017,2022),F):
    f=base/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
    assert sha(f.read_bytes())==h
    rows=pd.read_csv(f,usecols=['datetime_utc','close'])
    ts=pd.to_datetime(rows.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert np.all((ts>=stamp(year))&(ts<stamp(year+1))&(ts%60==0)) and np.all(np.diff(ts)>0)
    cl[(ts-start)//60]=rows.close.to_numpy()
o=(t//86400-1)*86400
j=((o-start)//60-2)[:,None]-np.arange(1440,-1,-1)
assert np.all(start+60*(j+1)<=o[:,None]-60)
C=cl[np.maximum(j,0)]
ok=(j[:,0]>=0)&np.isfinite(C).all(1)&(C>0).all(1)

L=np.log(np.where(ok[:,None],C,1))
amp=np.where(ok,np.max(L,1)-np.min(L,1),np.nan)
order=(np.argmax(L,1)<np.argmin(L,1)).astype(float)-.5
train=ok&(t<stamp(2020)); monitor=t>=stamp(2020)
frozen=np.nanmedian(amp[train])
timeline=pd.Series(amp,index=pd.to_datetime(t,unit='s',utc=True))
clock=pd.date_range(timeline.index.min(),timeline.index.max(),freq='D')
assert clock[-1]<pd.Timestamp('2022-01-01',tz='UTC')
roll=timeline.reindex(clock).shift(1).rolling(64,min_periods=48).median()
r=roll.reindex(timeline.index).to_numpy()
rLag=roll.shift(7).reindex(timeline.index).to_numpy()
common=ok&np.isfinite(r)&np.isfinite(rLag)
tr=common&(t<stamp(2020))
score=common&monitor
def model(X):
    u=X[tr].mean(0);sd=np.maximum(X[tr].std(0),1e-8)
    A=(X[tr]-u)/sd
    beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
    out=q.copy();out[score]=np.clip(q[score]+.25*((X[score]-u)/sd)@beta,0,1)
    return out,sha(np.r_[u,sd,beta].astype('<f8').tobytes())
models={'twin':(q,None),'order':model(order[:,None])}
for name,th in [('fixed',frozen),('causal',r),('delayed',rLag)]:
    A=(amp>=th).astype(float)-.5
    models[name+'_additive']=model(np.c_[order,A])
    models[name+'_joint']=model(np.c_[order,A,order*A])
out={'monitor':int(monitor.sum()),'eligible_monitor':int(score.sum()),'eligible_train':int(tr.sum()),'arms':{}}
ref=(q>p)==y
for name,(pred,model_id) in models.items():
   d=pred>p;hit=d==y
   z={'fit':model_id,'prediction_hash':sha(d[monitor].tobytes()),'panels':{}}
   for key,m in [('2020-21',monitor),('2020',monitor&(t<stamp(2021))),('2021',t>=stamp(2021))]:
     w=hit[m]; Y=y[m]
     z['panels'][key]={'n':int(m.sum()),'ba':float((w[Y].mean()+w[~Y].mean())/2),
       'repairs':int((hit&~ref&m).sum()),'harms':int((~hit&ref&m).sum()),'flips':int((d[m]!=(q[m]>p[m])).sum()),'brier':float(np.mean((pred[m]-Y)**2))}
   out['arms'][name]=z
print(json.dumps(out,indent=2,sort_keys=True))
