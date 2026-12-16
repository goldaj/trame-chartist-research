import hashlib, json, pathlib, sys
import numpy as np
import pandas as pd
def sha(data): return hashlib.sha256(data).hexdigest()
def st(d):return int(np.datetime64(d,'s').astype(int))
src=pathlib.Path(sys.argv[1]); H=3600; D=24*H
pin='72f784baaad19c257eb017dc46c785bcf859a328'
base=src/'exotic115/private_predictions.npz'
assert sha(base.read_bytes())=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(base,allow_pickle=False) as f: t,y,q,p=[f[k] for k in ('t','y','cut','prior')]
y=y.astype(bool); o=t-H
assert t[-1]<st('2022') and np.all((np.diff(t)>0)&(np.diff(t)%H==0))
bpins='5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822 0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532 3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'.split()
epins='7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5 6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a 19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082 800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79'.split()
E={}; B={}; counts={}
for yr,bp,ep in zip(range(2018,2022),bpins,epins):
    fn=src/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz'; assert sha(fn.read_bytes())==bp
    f=pd.read_csv(fn,usecols=['datetime_utc','close'])
    ts=pd.to_datetime(f.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
    assert np.all((st(str(yr))<=ts)&(ts<st(str(yr+1)))) and np.all(np.diff(ts)>0)
    take=(ts+60)%H==0
    B.update(zip(ts[take]+60,f.close.to_numpy()[take]))
    raw=(src/'ethlead_sources'/f'ethbtc-ohlc-{yr}.json').read_bytes();assert sha(raw)==ep
    data=json.loads(raw)['data']; assert data.get('market',data.get('pair'))=='ETH/BTC'
    seen=set()
    for r in data['ohlc']:
        sec=int(r['timestamp']); assert st(str(yr))<=sec<st(str(yr+1)) and sec%D==0 and sec not in seen
        seen.add(sec); op,hi,lo,cl,v=[float(r[k]) for k in ('open','high','low','close','volume')]
        if np.all(np.isfinite([op,hi,lo,cl,v])) and 0<lo<=min(op,cl)<=max(op,cl)<=hi and v>0:E[sec+D]=(op,hi,lo,cl,v)
    counts[str(yr)]=sum(st(str(yr))+D<=k<=st(str(yr+1)) for k in E)
X=np.zeros((len(t),2)); S=np.zeros((2,len(t),5)); ok=np.zeros(len(t),bool)
for i,u in enumerate(o):
    if u<st('2018'):continue
    rows=[B.get(u-k*H,np.nan) for k in range(7,0,-1)]
    if not np.all(np.isfinite(rows)) or min(rows)<=0:continue
    ret=np.clip(100*np.diff(np.log(rows)),-5,5)
    X[i]=np.sign(ret).mean(),ret[-1]/max(np.abs(ret).mean(),1e-8)
    for h in range(2):
        end=(u//D-1-2*h)*D
        assert end<=u-D
        j=[end-k*D for k in range(15)]; obs=[E.get(k) for k in j]
        if any(z is None for z in obs):break
        op,hi,lo,cl,v=obs[0]; g=np.sign(cl-op); b=(cl-op)/(hi-lo) if hi>lo else 0
        rank=sum(z[-1]<=v for z in obs[1:])/14-.5
        S[h,i]=g,b,rank,g*rank,b*X[i,0]
    else:ok[i]=True
train=ok&(t>=st('2018'))&(t<st('2020')); test=(t>=st('2020'))
assert test.sum()==17520 and train.sum()>13000
def fit(F,online):
    av=F[train].mean(axis=0);sd=np.maximum(F[train].std(axis=0),1e-8)
    z=np.clip((F-av)/sd,-4,4); a=(F[train]-av)/sd
    beta=np.linalg.solve(a.T@a/len(a)+.10*np.eye(a.shape[1]),a.T@(y[train]-q[train])/len(a))
    pred=q.copy()
    delta=np.zeros(F.shape[1]); cursor=int(np.searchsorted(t,st('2020')))
    for i in np.flatnonzero(test):
        if online:
            while t[cursor]<o[i]:
                if ok[cursor]:
                    assert cursor<i and t[cursor]<o[i]
                    delta=np.clip(.9995*delta+.008*z[cursor]*(int(y[cursor])-pred[cursor]),-.5,.5)
                cursor+=1
        if ok[i]:pred[i]=np.clip(q[i]+.25*(z[i]@(beta+delta)),0,1)
    return pred,sha(np.r_[av,sd,beta].astype('<f8').tobytes())
runs={'cut':(q,None),'btc_frozen':fit(X,False),'btc_online':fit(X,True),
      'eth_stale_online':fit(np.c_[X,S[1]],True),'eth_fresh_frozen':fit(np.c_[X,S[0]],False),
      'eth_fresh_online':fit(np.c_[X,S[0]],True)}
w0=(q>=p)==y
out={'protocol':pin,'train':int(train.sum()),'eth_valid_bars':counts,'support_sha':sha(t[ok&test].astype('<i8').tobytes()),'arms':{}}
for k,(score,h) in runs.items():
    direction=score>=p; w=direction==y
    assert np.array_equal(score[test&~ok],q[test&~ok])
    z={'model_sha':h,'direction_sha':sha(direction[test].tobytes())}
    for l,m in [('2020-21',test),('paired',test&ok),('2020',test&(t<st('2021'))),('2021',t>=st('2021'))]:
        yy=y[m];s=w[m];ba=(s[yy].mean()+s[~yy].mean())/2
        z[l]={'n':int(m.sum()),'ba':float(ba),'brier':float(np.mean((score[m]-y[m])**2)),
              'repairs':int((m&w&~w0).sum()),'harms':int((m&~w&w0).sum())}
    out['arms'][k]=z
w=(runs['eth_fresh_online'][0]>=p)==y
def blocks(d):
    ans=[]
    for yr in (2020,2021):
        m=np.flatnonzero((t>=st(str(yr)))&(t<st(str(yr+1))))
        vals=[]
        for i in range(0,len(m),168):
            j=m[i:i+168]; a=y[j]
            vals.append((a.sum(),(~a).sum(),d[j][a].sum(),d[j][~a].sum()))
        ans.append(np.array(vals))
    return ans
rg=np.random.default_rng(20261216)
ix=[rg.integers(len(b),size=(1024,len(b))) for b in blocks(np.zeros(len(y)))]
out['paired_lower_95']={}
for k in ('cut','btc_online','eth_stale_online','eth_fresh_frozen'):
    comp=(runs[k][0]>=p)==y
    a,b,c,d=sum(j[i].sum(axis=1) for i,j in zip(ix,blocks(w.astype('int8')-comp))).T
    out['paired_lower_95'][k]=float(np.quantile(.5*(c/a+d/b),.05))
print(json.dumps(out,indent=2,sort_keys=True))
