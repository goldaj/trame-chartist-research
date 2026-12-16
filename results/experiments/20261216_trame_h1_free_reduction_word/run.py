import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd

base=pathlib.Path(sys.argv[1])
priv=pathlib.Path(sys.argv[2])
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
F=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
f=base/'exotic115/private_predictions.npz'
assert sha(f.read_bytes())=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(f,allow_pickle=False) as d:t,y,q,p=[d[z] for z in ('t','y','cut','prior')]
y=y.astype(bool); start=stamp(2017);end=stamp(2022)
assert len(t)==43800 and np.all((t>=start)&(t<end)) and np.all(np.diff(t)>0)
cl=np.full((end-start)//60,np.nan)
for year,h in zip(range(2017,2022),F):
    f=base/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
    assert sha(f.read_bytes())==h
    rows=pd.read_csv(f,usecols=['datetime_utc','close'])
    ts=pd.to_datetime(rows.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert np.all((ts>=stamp(year))&(ts<stamp(year+1))&(ts%60==0)) and np.all(np.diff(ts)>0)
    cl[(ts-start)//60]=rows.close.to_numpy()
o=t-3600
j=((o-start)//60-2)[:,None]-np.arange(60,-1,-1)
assert np.all(start+60*(j+1)<=o[:,None]-60)
C=cl[np.maximum(j,0)]
ok=(j[:,0]>=0)&np.isfinite(C).all(1)&(C>0).all(1)
R=np.diff(np.log(np.where(ok[:,None],C,1)),axis=1)
tr=(t<stamp(2020))&ok
nz=np.abs(R[tr]); theta=float(np.median(nz[nz>0]));assert theta>0
sym=(np.sign(R)*(1+(np.abs(R)>=theta))).astype(np.int8)
perm=np.random.default_rng(12423).permutation(60)
def reduce(w):
    s=[]
    for z in w:
        z=int(z)
        if z==0:continue
        if s and s[-1]==-z:s.pop()
        else:s.append(z)
    return s
assert reduce([1,2,-1,-2])==[1,2,-1,-2] and reduce([1,-1,2,-2])==[]
def feat(S):
    x=np.zeros((len(S),5))
    for k,w in enumerate(S):
        s=reduce(w)
        if s:
            x[k]=len(s)/60,sum(s)/120,s[0]/2,s[-1]/2,sum(abs(a)!=abs(b) for a,b in zip(s,s[1:]))/59
    return x
B=np.stack([(sym==z).mean(1) for z in (-2,-1,1,2)],axis=1)
X=np.c_[B,feat(sym)]
W=np.c_[B,feat(sym[:,perm])]
np.testing.assert_array_equal(B,np.stack([(sym[:,perm]==z).mean(1) for z in (-2,-1,1,2)],axis=1))
def model(x):
    m=x[tr].mean(0);sd=np.maximum(x[tr].std(0),1e-8)
    A=(x[tr]-m)/sd
    b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
    out=q.copy();out[ok]=np.clip(q[ok]+.25*((x[ok]-m)/sd)@b,0,1)
    return out,sha(np.r_[m,sd,b].astype('<f8').tobytes())
fits={'cut':(q,None),'bag':model(B),'scrambled':model(W),'ordered':model(X)}
basehit=(q>=p)==y
def metric(h,y):return float((np.mean(h[y])+np.mean(h[~y]))/2)
assert abs(metric(basehit,y)-.55714)<1e-5,metric(basehit,y)
years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
ev=years>=2020
rng=np.random.default_rng(9823)
ix=np.flatnonzero(ev); out={'n':len(t),'eligible':int(ok.sum()),'train':int(tr.sum()),'monitor':int(ev.sum()),'threshold':theta,'anchors_sha':sha(t.astype('<i8').tobytes())}
boot=[]
for _ in range(1000):
    b=((rng.integers(len(ix),size=(int(np.ceil(len(ix)/168)),1))+np.arange(168))%len(ix)).ravel()[:len(ix)]
    boot.append(ix[b])
for name,(pred,model_id) in fits.items():
    direction=pred>=p;hit=direction==y
    z={'model_sha':model_id,'prediction_sha':sha(direction.tobytes())}
    for key,m in [('2017-21',np.ones(len(t),bool)),('2020-21',ev),('2020',years==2020),('2021',years==2021)]:
        z[key]={'n':int(m.sum()),'eligible':int((ok&m).sum()),'ba':metric(hit[m],y[m]),'brier':float(np.mean((pred[m]-y[m])**2)),
                'repairs':int((hit&~basehit&m).sum()),'harms':int((~hit&basehit&m).sum())}
    z['bootstrap_delta_p05_p95']=np.quantile([metric(hit[I],y[I])-metric(basehit[I],y[I]) for I in boot],[.05,.95]).tolist()
    out[name]=z
np.savez_compressed(priv,t=t,eligible=ok,**{k:v[0]>=p for k,v in fits.items()})
print(json.dumps(out,indent=2,sort_keys=True))
