import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd

base=pathlib.Path(sys.argv[1])
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
F=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
f=base/'exotic115/private_predictions.npz'
assert sha(f.read_bytes())=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(f,allow_pickle=False) as d:t,y,q,p=[d[z] for z in ('t','y','cut','prior')]
y=y.astype(bool); start=stamp(2017);end=stamp(2022)
assert len(t)==43800 and np.all((t>=start)&(t<end)) and np.all(np.diff(t)>0)
cl=np.full((end-start)//60,np.nan); vol=cl.copy()
for year,h in zip(range(2017,2022),F):
    f=base/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
    assert sha(f.read_bytes())==h
    rows=pd.read_csv(f,usecols=['datetime_utc','close','volume'])
    ts=pd.to_datetime(rows.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert np.all((ts>=stamp(year))&(ts<stamp(year+1))&(ts%60==0)) and np.all(np.diff(ts)>0)
    cl[(ts-start)//60]=rows.close.to_numpy(); vol[(ts-start)//60]=rows.volume.to_numpy()
o=t-3600
j=((o-start)//60-2)[:,None]-np.arange(60,-1,-1)
assert np.all(start+60*(j+1)<=o[:,None]-60)
C=cl[np.maximum(j,0)]
ok=(j[:,0]>=0)&np.isfinite(C).all(1)&(C>0).all(1)

V=vol[np.maximum(j[:,1:],0)]; vtotal=np.nansum(V,1)
ok=ok&np.isfinite(V).all(1)&(V>=0).all(1)&(vtotal>0)
L=np.log(np.where(ok[:,None],C,1))
amp=L.max(1)-L.min(1)
P=np.divide(L-L.min(1,keepdims=True),amp[:,None],out=np.zeros_like(L),where=amp[:,None]>0)
W=np.divide(np.nan_to_num(V),vtotal[:,None],out=np.zeros_like(V),where=vtotal[:,None]>0)
assert np.allclose(W[ok].sum(1),1)
b=np.c_[P[:,-1]-P[:,0],P[:,-1],np.argmin(P,1)/60,np.argmax(P,1)/60,amp]
def area(w):
    Q=np.c_[np.zeros(len(w)),np.cumsum(w,axis=1)]
    return .5*np.sum(P[:,:-1]*Q[:,1:]-P[:,1:]*Q[:,:-1],axis=1)
assert np.allclose(area(W),.5*(P[:,0]+np.sum((P[:,1:]+P[:,:-1])*W,axis=1)-P[:,0]-P[:,-1]))
perm=np.random.default_rng(190916).permutation(60)
wits={'real':area(W),'reverse':area(W[:,::-1]),'permuted':area(W[:,perm]),'uniform':area(np.ones_like(W)/60)}
tr=ok&(t<stamp(2020));te=t>=stamp(2020);s=ok&te
def model(X):
  u=X[tr].mean(0);sd=np.maximum(X[tr].std(0),1e-8)
  A=(X[tr]-u)/sd
  coeff=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
  out=q.copy();out[s]=np.clip(q[s]+.25*((X[s]-u)/sd)@coeff,0,1)
  return out,sha(np.r_[u,sd,coeff].astype('<f8').tobytes())
models={'cut':(q,None),'endpoints':model(b),**{k:model(np.c_[b,z]) for k,z in wits.items()}}
ref=(q>=p)==y; out={'eligible_train':int(tr.sum()),'eligible_monitor':int(s.sum()),'arms':{}}
for k,(val,f) in models.items():
   d=val>=p;hit=d==y
   z={'fit':f,'prediction_hash':sha(d[te].tobytes()),'panels':{}}
   for h,m in [('2020-21',te),('2020',te&(t<stamp(2021))),('2021',t>=stamp(2021))]:
     w=hit[m]; Y=y[m]
     z['panels'][h]={'n':int(m.sum()),'ba':float((w[Y].mean()+w[~Y].mean())/2),
       'repairs':int((hit&~ref&m).sum()),'harms':int((~hit&ref&m).sum()),'flips':int((d[m]!=(q[m]>=p[m])).sum()),'brier':float(np.mean((val[m]-Y)**2))}
   out['arms'][k]=z
print(json.dumps(out,indent=2,sort_keys=True))
