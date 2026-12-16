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

Y=np.log(np.where(ok[:,None],C,1))
amp=Y.max(1)-Y.min(1)
N=np.divide(Y-Y.min(1,keepdims=True),amp[:,None],out=np.zeros_like(Y),where=amp[:,None]>0)
base=np.c_[N[:,-1]-N[:,0],N[:,-1],np.argmin(N,axis=1)/60,np.argmax(N,axis=1)/60,amp]
def bars(row):
    x=row.tolist(); p=[-1]*len(x); ans=[]
    def find(i):
        while p[i]!=i:
            p[i]=p[p[i]];i=p[i]
        return i
    for i in sorted(range(len(x)),key=x.__getitem__):
        p[i]=i
        for j in (i-1,i+1):
            if 0<=j<len(p) and p[j]!=-1:
                a,b=find(i),find(j)
                if a==b:continue
                if (x[a],a)>(x[b],b):a,b=b,a
                p[b]=a
                if x[i]>x[b]:ans.append(x[i]-x[b])
    return ans
assert not bars(np.arange(7)) and not bars(np.arange(7)[::-1])
fixture=np.array([0.,1.,0.,1.])
assert sorted(bars(fixture))==sorted(bars(fixture[::-1])) and bars(fixture)!=bars(np.sort(fixture))
perm=np.random.default_rng(648100).permutation(61)
np.testing.assert_array_equal(np.sort(N[:,perm],axis=1),np.sort(N,axis=1))
def features(w):
    out=[]
    for row in w:
        b=bars(row); c=bars(1-row)
        out.append([val for a in (b,c) for val in (len(a)/61,max(a,default=0),sum(a)/len(a) if a else 0)])
    return np.asarray(out)
P=features(N); W=features(N[:,perm])
tr=ok&(t<stamp(2020));te=t>=stamp(2020)
def model(x):
    m=x[tr].mean(0);sd=np.maximum(x[tr].std(0),1e-8)
    A=(x[tr]-m)/sd
    b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr].astype(float)-q[tr])/len(A))
    out=q.copy();I=ok&te;out[I]=np.clip(q[I]+.25*((x[I]-m)/sd)@b,0,1)
    return out,sha(np.r_[m,sd,b].astype('<f8').tobytes())
fits={'cut':(q,None),'endpoints':model(base),'scrambled':model(np.c_[base,W]),'ordered':model(np.c_[base,P])}
ref=(q>=p)==y
out={'n':len(t),'eligible':int(ok.sum()),'train':int(tr.sum()),'monitor':int(te.sum()),'arms':{}}
for name,(pred,model_id) in fits.items():
    direction=pred>=p;hit=direction==y
    z={'model_sha':model_id,'prediction_sha':sha(direction[te].tobytes())}
    for key,m in [('2020-21',te),('2020',te&(t<stamp(2021))),('2021',t>=stamp(2021))]:
        a=hit[m]; Y=y[m]
        z[key]={'n':int(m.sum()),'ba':float((a[Y].mean()+a[~Y].mean())/2),'brier':float(np.mean((pred[m]-Y)**2)),
                'repairs':int((hit&~ref&m).sum()),'harms':int((~hit&ref&m).sum())}
    out['arms'][name]=z
print(json.dumps(out,indent=2,sort_keys=True))
