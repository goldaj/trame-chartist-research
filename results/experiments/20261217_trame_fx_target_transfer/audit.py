"""Chronological transfer check with a locked synthetic token."""
import gzip,hashlib,json,sys
from pathlib import Path
import numpy as np
import pandas as pd
fx,root=map(Path,sys.argv[1:3])
raw=gzip.decompress(fx.read_bytes())
assert hashlib.sha256(raw).hexdigest()=='d1a384fb0c65c0e67a11a36398f8a2910db4b50d39c35af7e6cf2ca9f19fa6e6'
v=np.frombuffer(raw,dtype='uint8');a=v.astype(float)-127;a[v==255]=np.nan
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
t=np.arange(at(2017),at(2022),3600)
assert len(a)==len(t)
bars=[]
for year in range(2017,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz',usecols=['datetime_utc','open','close'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
 assert g['t'].min()>=at(year) and g['t'].max()<at(year+1)
 b=g.groupby(g['t']//3600*3600).agg(o=('open','first'),c=('close','last'),n=('t','size'))
 r=10000*(b.c/b.o-1)
 b['r']=np.clip(np.sign(r)*np.floor(np.abs(r)+.5),-127,127)
 bars.append(b.loc[b.n==60,'r'])
btc=pd.concat(bars).reindex(t).to_numpy()
assert btc.shape==a.shape
I=np.arange(4,len(t)); lags=[4,3,2]
matched=I[np.isfinite(a[I])&np.isfinite(btc[I])&(a[I]!=0)&(btc[I]!=0)&
          np.isfinite(a[I[:,None]-lags]).all(1)&np.isfinite(btc[I[:,None]-lags]).all(1)]
T=t[matched];train=T<at(2020);test=~train
def wrapped(v):
 X=v[matched[:,None]-lags]; S=np.sign(X).astype(int)+1
 y=v[matched]>0; q=np.quantile(abs(X[train,-1]),.75); prior=y[train].mean()
 def pred(code):
  n=int(code.max())+1
  c=np.bincount(code[train],minlength=n);u=np.bincount(code[train],weights=y[train],minlength=n)
  p=(u+12*prior)/(c+12)
  return p[code]>prior
 P={'last_sign':pred(S[:,-1]),'hour_of_week':pred((T//3600)%168),
    'token':pred((S@np.array([9,3,1]))*2+(abs(X[:,-1])>q))}
 base=P['last_sign']
 def measure(p,g):
  d=(p==y).astype(int)-(base==y).astype(int)
  _,ix=np.unique(T[g]//604800,return_inverse=True)
  agg=lambda x:np.bincount(ix,weights=x[g])
  a,b,c,e=agg(d*y),agg(d*~y),agg(y),agg(~y)
  ids=np.random.default_rng(15032).integers(len(a),size=(4096,len(a)))
  diff=50*(a[ids].sum(1)/c[ids].sum(1)+b[ids].sum(1)/e[ids].sum(1))
  return dict(n=int(g.sum()),ba=50*(p[g&y].mean()+(~p[g&~y]).mean()),
              repaired=int((g&(d>0)).sum()),harmed=int((g&(d<0)).sum()),ci=np.quantile(diff,[.025,.975]).tolist())
 groups=[test,(T>=at(2020))&(T<at(2021)),T>=at(2021)]
 return dict(train_n=int(train.sum()),threshold_bps=float(q),train_up=float(prior),
             models={k:[measure(v,g) for g in groups] for k,v in P.items()})
print(json.dumps({k:wrapped(v) for k,v in [('BTC',btc),('USDJPY',a)]},indent=2))
