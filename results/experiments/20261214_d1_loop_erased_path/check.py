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
 x=pd.read_csv(f,usecols=['datetime_utc','open','close']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close']].to_numpy());assert np.isfinite(pr).all()
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=pr[r-1,1]-pr[l,0]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert t.max()<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(24,8,-2)] for v in o])
J=np.isfinite(X).all(1); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))
def process(w):
 h=[0];stack=[0];last={0:0};strict=(0,0,0,0,0);raw=(0,0)
 def sg(x):return int(x>0)-int(x<0)
 for i,v in enumerate(w,1):
  x=h[-1]+v;h.append(x)
  if x in last:
   j=last[x]
   dif=[r-x for r in h[j+1:i]]
   if raw[1]==0 and len(set(dif))>=2:raw=(sg(sum(dif)),i)
  if x in stack:
   j=stack.index(x);gone=stack[j+1:];del stack[j+1:]
   if strict[4]==0 and len(gone)>=2:
    sa=sum(r-x for r in gone);ta=sum(dif);strict=(sg(sa),sg(ta),sg(ta-sa),sg(v),i)
  else:stack.append(x)
  last[x]=i
 return strict,raw
assert process([1,2,-1,-2])[0]==(1,1,0,-1,4)
assert process([-1,2,2,-2,-1])[0]==(0,1,1,-1,5)
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))
ans={}
for name,lo,cut in [('long',1483228800,1577836800),('near',1577836800,1609459200)]:
 tr=(t[J]<cut)&(o[J]>=lo); te=o[J]>=cut
 A=np.abs(X); thresholds=np.median(A[tr][A[tr]>0]); K=1+(A>thresholds); S=np.sign(X).astype(int)
 parsed=[process(w) for w in (S*K).tolist()]
 R=np.array([v[0] for v in parsed]); D=np.array([v[1] for v in parsed])
 assert not any(process(w)[0][4] for w in S.tolist())
 F=np.column_stack([R[:,:4],D[:,0]])
 C=np.column_stack([R[:,4],R[:,4],R[:,4],R[:,4],D[:,1]])
 pp={'twin':p}
 for j,k in enumerate(['stack','raw_same','residual','last','raw_first']):
  v=F[:,j];train=tr&(C[:,j]>0); act=te&(C[:,j]>0);sd=v[train].std();v=(v-v[train].mean())/(sd if sd else 1); A0=v[train];P=L[J][train];Y=y[J][train]
  def loss(c):
   r=P+c*A0
   return np.mean(np.logaddexp(0,r)-Y*r)+.03*c*c
  f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
  u=p.copy();u[np.flatnonzero(J)[act]]=expit(L[J][act]+v[act]*f.x);pp[k]=u
 ans[name]={'train':int(sum(tr))}
 for yr,a,b in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
  if a<cut:continue
  w=(o>=a)&(o<b);s0=w[J]
  ans[name][yr]={k:score(w,u) for k,u in pp.items()}|dict(covered=int(sum(s0)),emitted=(C[s0]>0).sum(0).tolist(),strict_raw=int(sum(s0&(F[:,0]!=F[:,1]))),strict_jump=int(sum(s0&(F[:,0]!=F[:,2]))),strict_any=int(sum(s0&(C[:,0]!=C[:,4]))),opposed_close=int(sum(s0&(F[:,0]*F[:,3]<0))),residue_nonzero=int(sum(s0&(F[:,2]!=0))))
print(json.dumps(ans))
