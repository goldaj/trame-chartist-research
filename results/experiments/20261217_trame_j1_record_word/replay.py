import numpy as np,pandas as pd,hashlib,sys,json
from pathlib import Path
r=Path(sys.argv[1]); H=86400; cutoff=1640995200
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
p=r/'daily39/private_predictions.npz'; assert sha(p)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(p); assert (z['t']<cutoff).all()
A={}; B={}; C={}; hashes={}; rejected={}
for year in (2018,2019,2020,2021):
 f=r/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'; hashes[year]=sha(f)
 a=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(a['datetime_utc'],utc=True).astype('int64').to_numpy()//10**9
 assert (ts%60==0).all() and (np.diff(ts)>0).all() and (ts<cutoff).all()
 p=a['open'].to_numpy(); c=a['close'].to_numpy()
 rej=0
 for i in np.flatnonzero(ts%H==0):
  if i+1439>=len(ts) or ts[i+1439]-ts[i]!=H-60:rej+=1;continue
  pp=p[i:i+1440];cc=c[i:i+1440]
  if not np.all(np.isfinite(pp)) or not np.all(np.isfinite(cc)) or np.any(pp<=0) or np.any(cc<=0):rej+=1;continue
  high=low=pp[0]; events=[]; last=0
  for k,v in enumerate(cc[59::60],1):
   if v>high:
    high=v;events.append(1);last=k
   elif v<low:
    low=v;events.append(-1);last=k
  events=np.asarray(events,dtype=np.int8)
  fields=(last>12,int(np.count_nonzero(events[1:]!=events[:-1]))>=2)
  A[ts[i]+H]=(int(events[-1]) if events.size else 0,*fields)
  B[ts[i]+H]=(int(np.sign(cc[-1]-pp[0])),*fields)
  C[ts[i]+H]=(int(np.sign(events.sum())),*fields)
 rejected[year]=rej
o=(z['t']//H-1)*H;m=np.array([i in A and i-H in A for i in o])&(o>=1546300800)&(z['t']<cutoff)
o=o[m]; y=z['y'][m].astype(bool); p=z['additive'][m]>z['prior'][m];train=o<1609459200;test=~train
out=dict(train=int(train.sum()),monitor=int(test.sum()),invalid_days=rejected,sha=hashes)
if train.sum()<600 or test.sum()<300:print(json.dumps(out|{'status':'coverage_below_protocol'}));sys.exit(0)
wt=np.where(y[train],1/y[train].sum(),1/(~y[train]).sum())
ot=o[test];yt=y[test];pt=p[test];half=ot<1625097600
def ba(p,y):return float((p[y].mean()+(~p[~y]).mean())/2)
def run(key):
 g={}
 for i,w in zip(np.flatnonzero(train),wt):
  k=(key(o[i]),bool(p[i]));n,no,yes=g.get(k,(0,0.,0.));g[k]=(n+1,no+w*(not y[i]),yes+w*y[i])
 q=pt.copy()
 for j,i in enumerate(np.flatnonzero(test)):
  n,no,yes=g.get((key(o[i]),bool(p[i])),(0,0.,0.))
  if n>=32 and ((p[i] and no>yes) or (not p[i] and yes>no)):q[j]=not p[i]
 return q
rng=np.random.default_rng(20261216);n=len(yt);groups=[]
for a in [half,~half]:
 dd=ot//604800;groups.append([np.flatnonzero(a&(dd==d)) for d in np.unique(dd[a])])
draws=[];rows=[]
for _ in range(1000):
 ix=np.concatenate([b[j] for b in groups for j in rng.integers(0,len(b),len(b))])
 if yt[ix].any() and (~yt[ix]).any():draws.append(ix)
 ix=((rng.integers(0,n,(n+6)//7)[:,None]+np.arange(7))%n).ravel()[:n]
 if yt[ix].any() and (~yt[ix]).any():rows.append(ix)
def summar(q):
 def ci(d):return np.quantile([ba(q[ix],yt[ix])-ba(pt[ix],yt[ix]) for ix in d],[.025,.975]).tolist()
 return dict(ba=ba(q,yt),delta=ba(q,yt)-ba(pt,yt),repairs=int(((q==yt)&(pt!=yt)).sum()),harms=int(((q!=yt)&(pt==yt)).sum()),calendar_ci=ci(draws),rows_ci=ci(rows),half=[ba(q[a],yt[a])-ba(pt[a],yt[a]) for a in [half,~half]])
out.update(ref=ba(pt,yt),primary=summar(run(lambda o:A[o])),fixed=summar(run(lambda o:B[o])),unordered=summar(run(lambda o:C[o])),lag=summar(run(lambda o:A[o-H])),missing_interday=int((np.diff(ot)!=H).sum()),blocks=[len(x) for x in groups],start=int(ot.min()),end=int(ot.max()),reps=[len(draws),len(rows)])
print(json.dumps(out))
