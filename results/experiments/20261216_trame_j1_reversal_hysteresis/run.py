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
j=((o-start)//60-2)[:,None]-np.arange(2880,-1,-1)
assert np.all(start+60*(j+1)<=o[:,None]-60)
C=cl[np.maximum(j,0)]
ok=(j[:,0]>=0)&np.isfinite(C).all(1)&(C>0).all(1)
D=np.diff(np.log(np.where(ok[:,None],C[:,::60],1)),axis=1)
assert D.shape==(len(t),48)
last=D[:,24:]
scale=np.maximum(np.linalg.norm(D[:,:24],axis=1),1e-8)
simple=np.c_[last.sum(1),np.abs(last.sum(1)),np.linalg.norm(last,axis=1)]
tr=ok&(t<stamp(2020)); score=ok&(t>=stamp(2020))
assert tr.sum()>365 and score.sum()>500

def token(d):
    cumulative=np.cumsum(d)
    row=[]
    for h in (.25,.75):
        first=sign=count=hour=0; extreme=0.
        for i,x in enumerate(cumulative,1):
            if sign==0 and abs(x)>=h:
                sign=first=1 if x>0 else -1
                hour,count,extreme=i,1,x
            elif sign==1:
                extreme=max(extreme,x)
                if extreme-x>=h:
                    sign=-1;hour=i;count+=1;extreme=x
            elif sign==-1:
                extreme=min(extreme,x)
                if x-extreme>=h:
                    sign=1;hour=i;count+=1;extreme=x
        distance=abs(cumulative[-1]-extreme) if sign else 0.
        row+= [first,sign,count,hour/24,distance]
    return row

def features(variant):
    rows=[]
    for a,d,v in zip(o,last,scale):
        if variant=='reverse': d=d[::-1]
        if variant=='permute':
            d=np.random.default_rng(np.random.SeedSequence([20161216,int(a//86400)])).permutation(d)
        rows.append(token(d/v))
    return np.c_[simple,np.array(rows)]

def model(X):
    u=X[tr].mean(0);sd=np.maximum(X[tr].std(0),1e-8)
    A=(X[tr]-u)/sd
    beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
    out=q.copy();out[score]=np.clip(q[score]+.25*((X[score]-u)/sd)@beta,0,1)
    return out,sha(np.r_[u,sd,beta].astype('<f8').tobytes())

models={'twin':(q,None),'simple':model(simple)}
for name in ('real','reverse','permute'):
    models[name]=model(features(name))
out={'target_span_utc':[str(z) for z in pd.to_datetime(t[[0,-1]],unit='s',utc=True)],'eligible_train':int(tr.sum()),'eligible_monitor':int(score.sum()),'total_monitor':int((t>=stamp(2020)).sum()),'reference_sha256':sha((base/'daily39/private_predictions.npz').read_bytes()),'source_hashes':dict(zip(range(2017,2022),F)),'arms':{}}
ref=(q>p)==y
for name,(pred,model_id) in models.items():
   d=pred>p;hit=d==y
   z={'fit':model_id,'prediction_hash':sha(d[score].tobytes()),'panels':{}}
   for key,m in [('2020-21',score),('2020',score&(t<stamp(2021))),('2021',score&(t>=stamp(2021)))]:
     w=hit[m]; Y=y[m]
     z['panels'][key]={'n':int(m.sum()),'ba':float((w[Y].mean()+w[~Y].mean())/2),
       'repairs':int((hit&~ref&m).sum()),'harms':int((~hit&ref&m).sum()),'flips':int((d[m]!=(q[m]>p[m])).sum()),'brier':float(np.mean((pred[m]-Y)**2))}
   out['arms'][name]=z
print(json.dumps(out,indent=2,sort_keys=True))
