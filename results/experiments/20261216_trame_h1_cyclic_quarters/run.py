import numpy as np,pandas as pd,hashlib,sys,json
from pathlib import Path
r=Path(sys.argv[1])
p=r/'exotic115/private_predictions.npz'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(p)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p); assert (z['t']<1640995200).all()
def codes(year):
 f=r/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'
 a=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 tt=pd.to_datetime(a['datetime_utc'],utc=True).astype('int64').to_numpy()//10**9
 assert (tt%60==0).all() and (np.diff(tt)>0).all()
 out={}
 for i in np.flatnonzero(tt%3600==0):
  if i+59>=len(tt) or tt[i+59]-tt[i]!=3540:continue
  block=a.iloc[i:i+60]
  rv=np.log(block['close'].to_numpy()[14::15]/block['open'].to_numpy()[::15])
  if not np.isfinite(rv).all():continue
  token=tuple(np.argsort(np.argsort(rv,kind='stable'),kind='stable').tolist())
  out[int(tt[i]+3600)]=token
 return out,sha(f)
c20,h20=codes(2020);c21,h21=codes(2021); c=c20|c21
o=z['t']-3600
m=np.array([v in c for v in o])&(o>=1577836800)&(z['t']<1640995200)
o=o[m]; y=z['y'][m]; cut=z['cut'][m]>z['prior'][m]
t=[c[x] for x in o]; tr=o<1609459200; te=~tr
ytr=y[tr]; wt=np.where(ytr,1/ytr.sum(),1/(len(ytr)-ytr.sum()))
def model(transform):
 stats={}
 for i,w in zip(np.flatnonzero(tr),wt):
  k=(transform(t[i]),bool(cut[i])); cnt,no,yes=stats.get(k,(0,0.,0.))
  stats[k]=(cnt+1,no+w*(not y[i]),yes+w*y[i])
 pred=cut[te].copy()
 for j,i in enumerate(np.flatnonzero(te)):
  n,no,yes=stats.get((transform(t[i]),bool(cut[i])),(0,0.,0.))
  if n>=32 and ((cut[i] and no>yes) or (not cut[i] and yes>no)):pred[j]=not cut[i]
 return pred
orig=model(lambda x:x);rev=model(lambda x:x[::-1]);rot=model(lambda x:min(x[i:]+x[:i] for i in range(4)))
assert np.array_equal(orig,rev)
yt=y[te];bt=cut[te];ot=o[te]
def score(p,y):return .5*((p[y]).mean()+(~p[~y]).mean())
def summar(p):
 rng=np.random.default_rng(20261216); n=len(yt); dd=[]
 for b in range(1000):
  ix=((rng.integers(0,n,(n+167)//168)[:,None]+np.arange(168))%n).ravel()[:n]
  dd.append(score(p[ix],yt[ix])-score(bt[ix],yt[ix]))
 half=ot<1625097600
 return dict(ba=score(p,yt),delta=score(p,yt)-score(bt,yt),corr=int(((p==yt)&(bt!=yt)).sum()),harm=int(((p!=yt)&(bt==yt)).sum()),ci=np.quantile(dd,[.025,.975]).tolist(),half=[score(p[q],yt[q])-score(bt[q],yt[q]) for q in [half,~half]])
print(json.dumps(dict(train=int(tr.sum()),monitor=int(te.sum()),start=int(ot.min()),end=int(ot.max()),missing_interhour=int((np.diff(ot)!=3600).sum()),ref=score(bt,yt),ordered=summar(orig),cyclic=summar(rot),h20=h20,h21=h21)))
