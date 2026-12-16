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
def features(A): return np.c_[A.sum(1),np.abs(A.sum(1)),np.linalg.norm(A,axis=1)]
Folds={2018:1512950400,2019:1544486400,2020:1576022400,2021:1607644800}
M=json.loads((base/'daily39/metrics.json').read_text())
assert len(t)==1826 and all(M['folds'][str(k)]['last_training_label']==v for k,v in Folds.items())
last=D[:,24:]
X0=features(last)
vol=np.maximum(np.linalg.norm(D[:,:24],axis=1),1e-8)
Dnorm=last/vol[:,None]
fft=np.exp((-2j*np.pi/24)*np.outer(np.arange(24),[1,2]))
def spectra(d):
    flow=[np.maximum(d,0),np.maximum(-d,0),d*d]
    return np.concatenate([np.divide(x@fft,x.sum(1)[:,None],out=np.zeros((len(x),2),complex),where=x.sum(1)[:,None]>0) for x in flow],axis=1)
C=spectra(Dnorm)
shifts=[int(np.random.default_rng(np.random.SeedSequence([20261216,int(x//86400)])).integers(24)) for x in o]
CR=spectra(np.array([np.roll(x,j) for x,j in zip(Dnorm,shifts)]))
assert np.allclose(abs(C),abs(CR),atol=1e-12)
Xa=np.c_[X0,abs(C)]
Xb=np.c_[Xa,C.real,C.imag]
Xc=np.c_[Xa,CR.real,CR.imag]
P={k:q.copy() for k in ('twin','simple','phase_blind','clock','rotated')}
valid=np.zeros(len(t),bool)
for year,last in Folds.items():
    tr=ok&(t<=last); ma=ok&(t>=stamp(year))&(t<stamp(year+1))
    assert tr.sum()>300 and ma.sum()>=360
    valid|=ma
    for name,X in [('simple',X0),('phase_blind',Xa),('clock',Xb),('rotated',Xc)]:
        u=X[tr].mean(0);sd=np.maximum(X[tr].std(0),1e-8)
        A=(X[tr]-u)/sd
        beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
        P[name][ma]=np.clip(q[ma]+.25*((X[ma]-u)/sd)@beta,0,1)
ref=(q>p)==y
out={'folds':{},'train_cutoffs':Folds,'bootstrap_seed':20261216,'bootstrap_draws':4096,'block_days':14}
for k,ym in list((str(k),(t>=stamp(k))&(t<stamp(k+1))) for k in Folds)+[('pooled',valid)]:
    z=ym&valid;Y=y[z];rows={}
    for name,prob in P.items():
        pred=prob>p;hit=pred==y;w=hit[z]
        rows[name]={'n':int(z.sum()),'ba':float((w[Y].mean()+w[~Y].mean())/2),
          'repairs':int((hit&~ref&z).sum()),'harms':int((~hit&ref&z).sum()),'flips':int((pred[z]!=(q[z]>p[z])).sum()),
          'brier':float(np.mean((prob[z]-Y)**2))}
    out['folds'][k]=rows
Bs=[]
for year in Folds:
    i=np.flatnonzero(valid&(t>=stamp(year))&(t<stamp(year+1)))
    Bs.append([i[j:j+14] for j in range(0,len(i),14)])
clock=((P['clock']>p)==y).astype(float)
errT=clock-ref.astype(float)
errA=clock-((P['phase_blind']>p)==y).astype(float)
rng=np.random.default_rng(20261216); bt=[]; bm=[]
for _ in range(4096):
    i=np.concatenate([B[z] for B in Bs for z in rng.integers(len(B),size=len(B))])
    Y=y[i];gt=errT[i];ga=errA[i]
    bt.append((gt[Y].mean()+gt[~Y].mean())/2)
    bm.append((ga[Y].mean()+ga[~Y].mean())/2)
out['lower_95_paired_clock_minus_twin']=float(np.quantile(bt,.05))
out['lower_95_paired_clock_minus_phase_blind']=float(np.quantile(bm,.05))
print(json.dumps(out,indent=2,sort_keys=True))
