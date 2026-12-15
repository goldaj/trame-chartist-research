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
 x=pd.read_csv(f,usecols=['datetime_utc','open','close','volume','high','low']);d=pd.to_datetime(x.datetime_utc,utc=True)
 tt=d.to_numpy(dtype='datetime64[s]').astype('int64');assert np.all(np.diff(tt)>0) and np.all(tt%60==0) and max(tt)<1640995200
 pr=np.log(x[['open','close','high','low']].to_numpy());vol=x['volume'].to_numpy();assert np.isfinite(pr).all() and np.isfinite(vol).all() and min(vol)>=0
 boundaries=np.r_[0,np.flatnonzero(np.diff(tt//3600))+1,len(tt)]
 for l,r in zip(boundaries[:-2],boundaries[2:]):
  if r-l==120 and tt[l]%7200==0 and tt[r-1]-tt[l]==7140:
   bank[int(tt[l])]=pr[r-1,1]
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(pred);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y,p,s=z['y'].astype(bool),z['additive'],z['prior'];B=p>s;o=t-86400;assert np.all(o%86400==0)
X=np.array([[bank.get(int(v)-j*3600,np.nan) for j in range(26,8,-2)] for v in o])
J=np.isfinite(X).all(1); X=X[J];M=o.astype('datetime64[s]').astype('datetime64[M]');L=logit(np.clip(p,1e-8,1-1e-8))




pairs=[('UUDDUUDD','UDUUDDUD'),('UUDDDUUD','UDDUUUDD')]
def dist(a,b):
 x=list(range(len(b)+1))
 for c in a:
  q=[x[0]+1]
  for i,d in enumerate(b):q.append(min(q[-1]+1,x[i+1]+1,x[i]+(c!=d)))
  x=q
 return x[-1]
def symbol(p,T):
 a,b=(dist(p,m) for m in T);return int(b>a)-int(b<a)
def table(T):
 states={}
 def trie(p):
  if len(p)==8:S={symbol(p,T)}
  else:S=set.union(*(trie(p+c) for c in 'UDF'))
  states[p]=S;return S
 trie('');assert len(states)==9841;return states
tables=[table(T) for T in pairs]
C=np.diff(X,axis=1);assert C.shape[1]==8
tr=(o[J]>=1483228800)&(t[J]<1577836800)
assert sum(tr)>360
lim=np.quantile(np.abs(C[tr]),.2)
F=[]
for row in C:
 w=''.join('F' if abs(x)<=lim else ('U' if x>0 else 'D') for x in row)
 rr=[]
 for T,S in zip(pairs,tables):
  c=symbol(w,T);k=next(i for i in range(1,9) if len(S[w[:i]])==1)
  assert S[w[:k]]=={c};rr.append((c,k))
 F.append(rr)
F=np.array(F);both=np.all(F[:,:,1]<=7,axis=1)
assert sum(tr&both)>100
def score(w,u):
 q=u>s;f=(q!=B)&(q==y);h=(q!=B)&(q!=y)
 Z=np.array([[int(sum(v&f&(y==c)))-int(sum(v&h&(y==c))) for c in (0,1)]+[sum(v&(y==c)) for c in (0,1)] for k in np.unique(M[w]) for v in [w&(M==k)]])
 rng=np.random.default_rng(42); R=Z[rng.integers(0,len(Z),(4096,len(Z)))].sum(1);ok=np.all(R[:,2:]>0,axis=1)
 return dict(ba=float(np.mean([np.mean((q==y)[w&(y==c)]) for c in (0,1)])),r=int(sum(w&f)),h=int(sum(w&h)),n=int(sum(w)),q05=float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05)),brier=float(np.square(u[w]-y[w]).mean()))




res={'train':int(sum(tr)),'train_both_early':int(sum(tr&both))}
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 w=(o>=lo)&(o<hi);after=w[J]
 out={'TWIN':score(w,p),'covered':int(sum(after)),'common_early':int(sum(after&both)),
      'discordant_verdict':int(sum(after&(F[:,0,0]!=F[:,1,0]))),'discordant_common_early':int(sum(after&both&(F[:,0,0]!=F[:,1,0])))}
 arms={}
 for i,typ in enumerate(('initial','symmetric')):
  q0=F[:,i,0].astype(float);out[typ+'_freq']=[int(sum(after&(q0==x))) for x in (-1,0,1)]
  for label,active in [('terminal',np.ones_like(both)),('early',both)]:
   fitting=tr&active;deploy=after&active;q=(q0-q0[fitting].mean())/(q0[fitting].std() or 1)
   ph=L[J][fitting];y0=y[J][fitting]
   def loss(c):
    z0=ph+c*q[fitting];return np.mean(np.logaddexp(0,z0)-y0*z0)+.03*c*c
   f=minimize_scalar(loss,method='bounded',bounds=(-10,10));assert f.success and abs(f.x)<9
   u=p.copy();u[np.flatnonzero(J)[deploy]]=expit(L[J][deploy]+q[deploy]*f.x)
   out[typ+'_'+label]=score(w,u)
   eligibility=np.zeros_like(w);eligibility[np.flatnonzero(J)[deploy]]=True
   arms[typ+'_'+label]=(eligibility,w&((u>s)!=B))

 err=(B!=y)&w
 wt=np.where(y,50/sum(y&w),50/sum(~y&w)); labels=list(arms)
 union=np.logical_or.reduce([f for _,f in arms.values()])&err
 h=np.logical_or.reduce([f for _,f in arms.values()])&w&~err
 uniq={}
 for k,(g,q) in arms.items():
  others=np.logical_or.reduce([f for j0,(_,f) in arms.items() if j0!=k])
  uniq[k]=int(sum(q&err&~others))
 rng=np.random.default_rng(8153); vv=[];plan=[]
 for avail,f in arms.values():
  for mo in np.unique(M[w]):
   for sign in (False,True):
    ix=np.flatnonzero(avail&(M==mo)&(B==sign));n=int(sum(f[ix]))
    if n:plan.append((ix,n))
 for _ in range(1024):
  picked=np.zeros_like(w)
  for ix,n in plan:picked[rng.choice(ix,n,replace=False)]=True
  vv.append(float(wt[picked&err].sum()))
 pp=float(wt[union].sum())

 usable=np.zeros_like(w); usable[np.flatnonzero(J)[after]]=True
 early=np.zeros_like(w); early[np.flatnonzero(J)[after&both]]=True
 Fmat=np.stack([f for _,f in arms.values()],axis=1)
 touched=np.any(Fmat,axis=1);fixed=float(sum(touched&~usable))
 assert fixed==0
 strata=[];expect=0.
 for mo in np.unique(M[w]):
  for sign in (False,True):
   for state in (False,True):
    ix=np.flatnonzero(usable&(M==mo)&(B==sign)&(early==state))
    n=int(sum(touched[ix]))
    if n:
     code=Fmat[ix]@np.array([1,2,4,8]);hist=np.bincount(code,minlength=16)
     strata.append((ix,code,hist,n))
     expect+=float(wt[ix][err[ix]].sum())*n/len(ix)
 rg=np.random.default_rng(8153);jj=[]
 for _ in range(1024):
  picked=np.zeros_like(w)
  for ix,code,hist,n in strata:
   perm=rg.permutation(code)
   assert np.array_equal(np.bincount(perm,minlength=16),hist)
   picked[ix]=perm>0
   assert int(sum(picked[ix]))==n
  assert int(sum(picked))==int(sum(touched))
  jj.append(float(wt[picked&err].sum()))
 out['joint_placebo']=dict(n_touched=int(sum(touched)),expected_pp=expect,median_pp=float(np.median(jj)),
    mean_sim=float(np.mean(jj)),ge=float(np.mean(np.array(jj)>=pp-1e-10)),strata=len(strata))
 out['oracle']=dict(repairs=int(sum(union)), harms=int(sum(h)), unique=uniq, marginal_pp=pp,
      score=out['TWIN']['ba']*100+pp, placebo_med=float(np.median(vv)), placebo_ge=float(np.mean(np.array(vv)>=pp-1e-10)))
 res[str(yr)]=out

print(json.dumps(res))
