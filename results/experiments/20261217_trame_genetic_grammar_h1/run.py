"""Chronological genetic-vs-random search over the token itself."""
import hashlib,itertools,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
root=Path(sys.argv[1])
def at(y):return int(np.datetime64(f'{y}-01-01','s').astype(int))
annual=[]
for yr in range(2016,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','open','high','low','close','volume'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
 assert at(yr)<=g.t.min()<=g.t.max()<at(yr+1)
 assert np.isfinite(g).all().all() and (g.low>0).all() and (g.volume>=0).all()
 q=g.groupby(g.t//3600*3600).agg(open=('open','first'),close=('close','last'),high=('high','max'),low=('low','min'),volume=('volume','sum'),n=('t','size'))
 annual.append(q[q.n==60].drop(columns='n'))
a=pd.concat(annual).reindex(np.arange(at(2016),at(2022),3600))
lc=np.log(a.close); rr=lc.diff()
F={f'R{k}':lc.diff(k) for k in (1,2,4,8,16)}
F.update(body=np.log(a.close/a.open),range=np.log(a.high/a.low),
         position=(a.close-a.low)/(a.high-a.low).replace(0,np.nan),
         short_long=lc.diff(2)-lc.diff(8)/4,rough=rr.diff().abs().rolling(3,min_periods=3).mean(),
         volume=a.volume/a.volume.shift().rolling(24,min_periods=24).mean(),
         normalized=rr/rr.shift().rolling(24,min_periods=24).std().replace(0,np.nan))
features=list(F)
p=root/'exotic115'/'private_predictions.npz'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p); t=z['t']; y=z['y'].astype(bool); base=z['cut']; prior=z['prior']
assert at(2017)<=t.min()<=t.max()<at(2022)
X=pd.DataFrame(F).reindex(t-7200).to_numpy()
assert np.array_equal(rr.reindex(t-3600).to_numpy()>0,y)
eligible=np.isfinite(X).all(1); ll=lambda p:-(y*np.log(p)+(~y)*np.log1p(-p))
loss=ll(base)
def folds(end,eval_mask):
 tr=(t<at(end))&eligible
 eval_mask=eval_mask&eligible
 bins={}
 for i in range(len(features)):
  for k,q in enumerate([.2,.3,.4]):
   lo,hi=np.quantile(X[tr,i],[q,1-q])
   bins[(i,k)]=(X[:,i]>lo).astype(np.int8)+(X[:,i]>hi)
 return tr,eval_mask,bins
fold=[folds(2018,(t>=at(2018))&(t<at(2019))),folds(2019,(t>=at(2019))&(t<at(2020)))]
hold=folds(2020,t>=at(2020))
def output(genome,conf):
 tr,ev,bins=conf
 if not genome:return base
 ix=np.zeros(len(t),dtype=np.int16)
 for gene in genome:ix=ix*3+bins[gene]
 n=3**len(genome)
 S=lambda w:np.bincount(ix[tr],weights=w[tr],minlength=n)
 nobs=S(np.ones(len(t)))
 # Add 20 pseudo-observations at the training mean CUT probability
 # for shrinkage of observed minus expected token logit.
 target=(S(y)+20*tr.dot(base)/tr.sum())/(nobs+20)
 expected=(S(base)+20*tr.dot(base)/tr.sum())/(nobs+20)
 adjustment=logit(target)-logit(expected)
 return np.where(eligible,expit(logit(base)+adjustment[ix]),base)
def score(gs,g):
 if g not in gs:
  a=[(loss-ll(output(g,conf)))[conf[1]].mean() for conf in fold]
  gs[g]=(float(min(a)),list(map(float,a)))
 return gs[g][0]
def uniform(rng):
 n=int(rng.integers(1,4));inds=sorted(rng.choice(len(features),size=n,replace=False))
 return tuple((int(i),int(rng.integers(3))) for i in inds)
def refine(rng,parents):
 p=dict(parents[int(rng.integers(len(parents)))])
 q=dict(parents[int(rng.integers(len(parents)))])
 for k,v in q.items():
  if rng.random()<.30 and len(p)<3:p.setdefault(k,v)
 n=int(rng.integers(3))
 if n==0 and len(p)>1:p.pop(int(rng.choice(list(p))))
 elif n==1 and p:p[int(rng.choice(list(p)))]=int(rng.integers(3))
 else:
  if len(p)>=3:p.pop(int(rng.choice(list(p))))
  choices=list(set(range(len(features)))-set(p))
  p[int(rng.choice(sorted(choices)))]=int(rng.integers(3))
 return tuple(sorted(p.items()))
def search(seed,mode):
 rng=np.random.default_rng(seed); S={(): (0.,[0.,0.])}; visited=set()
 while len(visited)<48:
  if mode=='random' or len(visited)<12 or rng.random()<.20:g=uniform(rng)
  else:
   elite=sorted(visited,key=lambda q:(-score(S,q),len(q),q))[:8]
   g=refine(rng,elite)
  if g in visited:continue
  visited.add(g);score(S,g)
 winner=min(S,key=lambda g:(-S[g][0],len(g),g))
 active=min(visited,key=lambda g:(-S[g][0],len(g),g))
 return dict(seed=seed,genome=winner,score=S[winner],tested=len(visited),
             best_nonempty=active,best_nonempty_score=S[active])
def measure(p,g):
 P=p>prior;B=base>prior
 d=(P==y).astype(int)-(B==y).astype(int)
 def ba(x):return 50*(x[g&y].mean()+(~x[g&~y]).mean())
 _,ix=np.unique(t[g]//604800,return_inverse=True)
 F=lambda x:np.bincount(ix,weights=x[g])
 u,v,w,x=F(d*y),F(d*~y),F(y),F(~y)
 sample=np.random.default_rng(12873).integers(len(u),size=(2048,len(u)))
 boot=50*(u[sample].sum(1)/w[sample].sum(1)+v[sample].sum(1)/x[sample].sum(1))
 return dict(n=int(g.sum()),token_available=int((g&eligible).sum()),cut_ba=ba(B),ba=ba(P),repairs=int((g&(d>0)).sum()),
             harms=int((g&(d<0)).sum()),logloss_gain=float((loss-ll(p))[g].mean()),
             paired_ci=np.quantile(boot,[.025,.975]).tolist())
result={}
for policy in ['random','genetic']:
 entries=[search(s,policy) for s in range(1530,1536)]
 r=min(entries,key=lambda r:(-r['score'][0],len(r['genome']),r['genome'],r['seed']))
 candidate=output(r['genome'],hold)
 test=t>=at(2020)
 result[policy]=dict(sweeps=entries,winner=r,active_grammar=bool(r['genome']),monitor=[measure(candidate,g) for g in [test,test&(t<at(2021)),t>=at(2021)]])
print(json.dumps(dict(features=features,eligible=int(eligible.sum()),report=result),indent=2))
