import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd
def sha(x):return hashlib.sha256(x).hexdigest()
def stamp(d):return int(np.datetime64(d,'s').astype(int))
src=pathlib.Path(sys.argv[1]); H=3600
B=src/'exotic115/private_predictions.npz'
assert sha(B.read_bytes())=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(B,allow_pickle=False) as d:t,y,q,p=[d[z] for z in ('t','y','cut','prior')]
y=y.astype(bool); start=stamp('2017'); end=stamp('2022')
assert len(t)==43800 and ((t>=start)&(t<end)).all()
bm=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
S={}
for yr,h in zip(range(2017,2022),bm):
    file=src/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert sha(file.read_bytes())==h
    rows=pd.read_csv(file,usecols=['datetime_utc','close'])
    sec=pd.to_datetime(rows.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert ((sec>=stamp(str(yr)))&(sec<stamp(str(yr+1)))&(sec%60==0)).all() and (np.diff(sec)>0).all()
    use=(sec+60)%H==0; S.update(zip(sec[use]+60,rows.close.to_numpy()[use]))
C={};manifest={}
for file in sorted((src/'crossvenue03').glob('coinbase_20??-??.json')):
    blob=file.read_bytes();manifest[file.name]=sha(blob)
    z=json.loads(blob);assert len(z)==169
    for row in z:
        sec=int(row[0]); end_bucket=sec+H; assert sec%H==0 and sec>=start and end_bucket<end and end_bucket not in C
        low,high,op,close=row[1:5]; assert 0<low<=close<=high and low<=op<=high
        C[end_bucket]=close
assert len(manifest)==20 and sha(json.dumps(manifest,separators=(',',':'),sort_keys=True).encode())=='fb3103ba146f3068aba220c731c0ee81047df3c0c0c0a314da74420776b86f1a'
o=t-H
def inputs(delay):
    ts=o[:,None]-H*np.arange(9,0,-1)-delay*H
    assert (ts.max(1)<=o-H).all()
    s=np.asarray([[S.get(k,np.nan) for k in row] for row in ts])
    c=np.asarray([[C.get(k,np.nan) for k in row] for row in ts])
    ok=(np.isfinite(s)&np.isfinite(c)&(s>0)&(c>0)).all(1)
    rel=np.log(np.where(ok[:,None],c/s,1)); d=np.diff(rel)
    x=np.c_[rel[:,-1]-np.median(rel[:,:-1],axis=1),d[:,-1]-d[:,:-1].mean(1),np.sign(d[:,-1])-np.sign(d[:,:-1].sum(1))]
    dy=np.diff(np.log(np.where(ok[:,None],s,1))); n=np.abs(dy).sum(1)
    b=np.c_[dy[:,-1],dy[:,:-1].sum(1),np.divide(dy.sum(1),n,out=np.zeros(len(dy)),where=n>0)]
    return x,b,ok
fresh,b,a=inputs(0); stale,_,b0=inputs(2); ok=a&b0
train=ok&(t<stamp('2020')); test=(t>=stamp('2020'));assert train.sum()>800
def fit(X):
    mu=X[train].mean(0);sd=np.maximum(X[train].std(0),1e-8)
    A=(X[train]-mu)/sd
    beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[train]-q[train])/len(A))
    support=ok&test
    a=q.copy();a[support]=np.clip(q[support]+.25*((X[support]-mu)/sd)@beta,0,1)
    return a,sha(np.r_[mu,sd,beta].astype('<f8').tobytes())
fits={'cut':(q,None),'bitstamp':fit(b),'basis':fit(np.c_[b,fresh]),'stale':fit(np.c_[b,stale])}
base=((q>=p)==y);out={'train':int(train.sum()),'paired_monitor':int((ok&test).sum()),'selection_anchor_sha':sha(t[ok].astype('<i8').tobytes()),'arms':{}}
for k,(a,h) in fits.items():
    direction=a>=p; rr=direction==y
    z={'model_sha':h,'direction_sha':sha(direction[test].tobytes())}
    for l,m in [('2020-21',test),('paired',test&ok),('2020',test&(t<stamp('2021'))),('2021',t>=stamp('2021'))]:
        yy=y[m];s=rr[m];ba=(s[yy].mean()+s[~yy].mean())/2
        z[l]={'n':int(m.sum()),'ba':float(ba),'brier':float(np.mean((a[m]-y[m])**2)),'repairs':int((m&rr&~base).sum()),'harms':int((m&base&~rr).sum())}
    out['arms'][k]=z
print(json.dumps(out,indent=2,sort_keys=True))
