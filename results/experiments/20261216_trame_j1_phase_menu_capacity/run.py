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
from fractions import Fraction
correct={k:(v>p)==y for k,v in P.items()}
ref=correct['twin']
out={}
menus={'simple':['simple'],'real':['simple','phase_blind','clock'],'full_including_rotation':['simple','phase_blind','clock','rotated']}
for year in ('pooled',2018,2019,2020,2021):
    m=valid if year=='pooled' else valid&(t>=stamp(year))&(t<stamp(year+1))
    nn=[int((m&(y==c)).sum()) for c in (False,True)]
    er=[int((m&(y==c)&~ref).sum()) for c in (False,True)]
    ba=1-sum(Fraction(e,2*n) for e,n in zip(er,nn))
    count=0; curr=ba
    for j in sorted(range(2),key=lambda j:nn[j]):
       for _ in range(er[j]):
         if curr>=Fraction(3,5):break
         count+=1;curr+=Fraction(1,2*nn[j])
    row={'n':int(m.sum()),'class_n_down_up':nn,'twin_errors_down_up':er,'twin_ba':float(ba),'min_perfect_repairs_60':count,'menus':{}}
    for name,keys in menus.items():
       switched=np.logical_or.reduce([correct[k] for k in keys])
       repair=m&~ref&switched
       harmful=m&ref&np.logical_or.reduce([~correct[k] for k in keys])
       num=[int((repair&(y==c)).sum()) for c in (False,True)]
       gain=sum(Fraction(r,2*n) for r,n in zip(num,nn))
       unique={k:int((m&~ref&correct[k]&~np.logical_or.reduce([correct[j] for j in keys if j!=k])).sum()) if len(keys)>1 else int(repair.sum()) for k in keys}
       row['menus'][name]={'oracle_ba':float(ba+gain),'repairs_down_up':num,'harmful_union':int(harmful.sum()),'unique_repairs':unique,'fraction_of_60_gap':float(gain/(Fraction(3,5)-ba)) if ba<Fraction(3,5) else None,'min_class_fraction_of_errors_repaired':min(r/e for r,e in zip(num,er))}
    out[str(year)]=row
print(json.dumps(out,indent=2,sort_keys=True))
