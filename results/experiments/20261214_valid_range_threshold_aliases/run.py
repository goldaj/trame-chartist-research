import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np

shas=['c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(w):
 def run(z):
  s=z[:,-1];eq=(z==s[:,None])[:,::-1]
  return s*np.cumprod(eq,axis=1).sum(axis=1)/z.shape[1]
 a=run(w);b=w[:,-1];c=w.mean(axis=1);d=run(w[:,::-1])
 return np.stack((a,b,c,d),axis=1)
f=features(np.array([[-1,-1,0,1,1],[-1,1,-1,0,1]]))
assert f[0,0]!=f[1,0] and np.allclose(f[0,1:3],f[1,1:3])
def load(path,y):
 st=dt.datetime(y,1,1,tzinfo=dt.timezone.utc)
 n=(dt.datetime(y+1,1,1,tzinfo=dt.timezone.utc)-st).days*1440
 a=np.full((n,4),np.nan)
 with gzip.open(path,'rt') as f:
  for row in csv.DictReader(f):
   t=dt.datetime.fromisoformat(row['datetime_utc'])
   assert t.year==y and t.second==0 and t.utcoffset()==dt.timedelta(0)
   i=int((t-st).total_seconds())//60
   if i==n-1: continue # Do not parse a price closing outside this calendar year.
   assert np.isnan(a[i,0]);a[i]=float(row['open']),float(row['high']),float(row['low']),float(row['close'])
 ok=np.isfinite(a.reshape(-1,1440,4)).all(axis=(1,2))
 a=a.reshape(-1,1440,4)
 closes=a[1:-1,119::120,3]
 hi=np.max(a[:-2,:,1],axis=1)[:,None];lo=np.min(a[:-2,:,2],axis=1)[:,None]
 w=(closes>hi).astype(int)-(closes<lo).astype(int)
 v=features(w);valid=ok[:-2]&ok[1:-1]&ok[2:]
 ts=int(st.timestamp())+(np.arange(len(v))+3)*86400
 return ts[valid],v[valid]

t,X=load(paths[0],2016)
u,Z=load(paths[1],2021)
with np.load(paths[2],allow_pickle=False) as g:
 tt=g['t'];idx=np.searchsorted(u,tt);take=(idx<len(u))&(u[np.minimum(idx,len(u)-1)]==tt)
Z=Z[idx[take]];assert (len(X),len(Z))==(363,362)
def cuts(x):
 out=set()
 for v in np.unique(x)[:-1]:
  mask=x>v
  a=np.packbits(mask).tobytes();b=np.packbits(~mask).tobytes()
  out.add(min(a,b))
 return out
out={}
for yr,W in [(2016,X),(2021,Z)]:
 for name,Y in [('full',W),('gate',W[np.abs(W[:,0])>=.25])]:
  A,B,C,D=(cuts(Y[:,i]) for i in range(4))
  out[f'{yr}:{name}']=dict(n=len(Y),terminal=len(A),sign=len(B),occupation=len(C),initial=len(D),
   shared_sign=len(A&B),terminal_not_sign=len(A-B),sign_not_terminal=len(B-A),
   shared_occ=len(A&C),terminal_not_occ=len(A-C),occ_not_terminal=len(C-A))
print(json.dumps(out,indent=2))
