import os,sys,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import minimize_scalar
base=Path(sys.argv[1]); pred=Path(sys.argv[2])
hashes=['4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e','5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822','0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c','cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70']
bank={}
for yr,h in zip(range(2017,2022),hashes):
 f=base/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close']].to_numpy());vol=x['volume'].to_numpy();assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=(pr[r-1,1]-pr[l,0],vol[l:r].sum())
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,(np.nan,np.nan)) for j in range(24,8,-2)] for v in o])
J=np.isfinite(X).all((1,2)); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))


def parse(w):
 for k in range(4,len(w)+1):
  r=w[:k,0];den=float(np.abs(r).sum())
  if not den:continue
  net=r.sum();chord=net*np.arange(1,k)/k
  u=(np.cumsum(r)[:-1]-chord)/den
  if min(u)<=-.125 and max(u)>=.125:
   a,b=float(max(u)),float(-min(u))
   return k,(a-b)/(a+b),float(net/den),int(np.sign(r[-1])),int(np.argmax(u)>np.argmin(u))*2-1
 return (0,0.,0.,0.,0.)
def fixture(seq):
 return np.c_[np.array(seq,dtype=float),np.zeros(len(seq))]
assert parse(fixture([2,-6,6,-2]))[0]==4
assert parse(fixture([1,1,1,1,1,1,1,1]))[0]==0
a=parse(fixture([3,-6,6,-2]));b0=parse(fixture([-3,6,-6,2]));assert a[0]==b0[0]==4 and np.allclose(a[1:],-np.asarray(b0[1:]))
D=np.array([parse(w) for w in X])
for w,z in zip(X,D):
 if z[0]:assert np.array_equal(z,parse(w[:int(z[0])]))
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))


from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor
F=np.c_[abs(p[J]-s[J]),B[J],D]
extra=[Path(x) for x in sys.argv[3:]]
H=['204059377f0098d2b4985c343d3b355bdb49cef80da10abdd686c03f2cbbcbdb','930154dc45fc5e766e052c52cb07b47296d4b702d159d5968f427867d5ef8ccd','b8f61f41e02140fbbf84c83196fa23f2ed7a30ae898dd88f22dbaaa7d7d368ac']
assert len(extra)==3
views=[]
for f,h,target,base_key in zip(extra,H,('oilsync','cross','cross'),('additive','base','base')):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 c=np.load(f);assert np.array_equal(c['t'],t) and np.array_equal(c['y'],y) and np.array_equal(c['prior'],s) and np.array_equal(c[base_key]>s,B)
 views.append((c[target]>s)!=B)
old=np.any(views,axis=0)
train=(t[J]<1577836800)&(o[J]>=1483228800)&(D[:,0]>0);after=(o[J]>=1577836800)&(D[:,0]>0)
T=F[train];mu=T.mean(0);sd=T.std(0);sd[sd==0]=1;Z=(F-mu)/sd;target=y[J][train].astype(float)-p[J][train]
arms={}
for tag,cols in [('content',list(range(F.shape[1]))),('margin',[0,1])]:
 model=HistGradientBoostingRegressor(max_iter=24,max_leaf_nodes=4,min_samples_leaf=30,l2_regularization=1,learning_rate=.05,random_state=42,early_stopping=False)
 q=Z[:,cols];model.fit(q[train],target)
 p0=p.copy();p0[np.flatnonzero(J)[after]]=np.clip(p[J][after]+model.predict(q[after]),1e-8,1-1e-8)
 arms[tag]=(p0>s)!=B
out={}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 w=(o>=lo)&(o<hi);Y=y[w];e=B!=y
 wt=w*np.where(y,50/sum(w&y),50/sum(w&~y));g=np.where(e,wt,-wt);base=float(wt[~e].sum())
 cap=base+float(wt[old&e].sum());opened=np.zeros(len(t),bool);opened[np.flatnonzero(J)[after]]=True
 out[yr]={'n':int(sum(w)),'base':base,'old_capacity':cap,'old_repairs':int(sum(w&old&e)),'arms':{}}
 for tag,f in arms.items():
  g0=w&f&~old;rep=int(sum(g0&e));harm=int(sum(g0&~e));gain=float(wt[g0&e].sum())
  groups=[]
  for m in np.unique(M[w]):
   for d in (0,1):
    q=w&(M==m)&(B==d)&opened&~old
    n=int(sum(q&g0))
    if n:groups.append((np.flatnonzero(q),n))
  rng=np.random.default_rng(42);null=np.array([sum(wt[q][e[q]].sum() for ix,n in groups for q in [rng.choice(ix,n,replace=False)]) for _ in range(4096)])
  out[yr]['arms'][tag]={'added':int(sum(g0)),'repair':rep,'harm':harm,'gain':gain,'union_oracle':cap+gain,'placebo_median_gain':float(np.median(null)),'null_ge':float(np.mean(null>=gain-1e-12)), 'total_flips':int(sum(f&w)),'standalone':base+float(g[f].sum())}
assert out[2021]['arms']['content']['total_flips']==52
print(json.dumps(out))
