import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read, bars
from research.trame_parallel.valid_midnight_marker import main as midnight_test
from research.s3r_exotic.dr8 import SOURCE
H=3600;D=24*H
root=Path('input')
assert sha256((root/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz').read_bytes()).hexdigest()==SOURCE
assert sha256(Path('daily39/private_predictions.npz').read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
ht,hx=read('H1',root,H)
sealed=ht<int(np.datetime64('2022','s').astype(int))
dt,dx=bars(ht[sealed],hx[sealed],D,H)
assert dt.max()<int(np.datetime64('2022','s').astype(int))
d=np.load('daily39/private_predictions.npz')
t,y,p,q=[d[k] for k in ('t','y','prior','additive')]
o=t-D
j=np.searchsorted(dt,t);i=np.searchsorted(dt,o)
assert (dt[j]==t).all() and (dt[i]==o).all() and (y==(dx[j,3]>dx[i,3])).all()
def cboe(n,h):
    p=Path('macro_sources')/f'{n}_2015_2021.csv'
    assert sha256(p.read_bytes()).hexdigest()==h
    a=np.genfromtxt(p,delimiter=',',names=True,dtype=None,encoding='utf8')
    return {np.datetime64(d,'D').astype(int):v for d,v in zip(a['date'],a['close'])}
v=cboe('vix','89240e92f156d99b81dae156c1affd4b7842467dc7db1bfc96378255250f7679')
w=cboe('vix3m','fd702d6da77b84d564b2ebd49e9b436b01980800c4663e188fbdff1069dd5853')
stamp=dt//D-1 # UTC civil day of completed window
rng={k:np.log(row[1]/row[2]) for k,row in zip(stamp,dx)}
k=np.array(sorted(set(v)&set(w)&set(rng)))
raw=np.array([[rng[j],v[j],w[j]] for j in k])
assert (np.diff(k)>0).all()
valid=np.isfinite(raw).all(1)&(raw>0).all(1)
pair=valid[1:]&valid[:-1]
f=np.log(raw[1:][pair]/raw[:-1][pair]);k=k[1:][pair]
obs=o//D
ix=np.searchsorted(k,obs-2,side='right')-1
assert (ix>=4).all() and (k[ix]<=obs-2).all() 
learn=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970<2019
qtr=(k>=k[ix[0]-4])&(k<=k[ix[learn][-1]])
mu=f[qtr].mean(0);sd=np.maximum(f[qtr].std(0),.001)
r=(f-mu)/sd
words=r[ix[:,None]-np.arange(4,-1,-1)]
def cycle(a):
    s=[(a[:,:,j]>a[:,:,l]).sum(1)>a.shape[1]/2 for j,l in [(0,1),(1,2),(2,0)]]
    ok=np.all(np.diff(np.sort(a,axis=2),axis=2)!=0,axis=(1,2))
    return np.where(ok, np.logical_and.reduce(s).astype(int)-np.logical_and.reduce([~i for i in s]),0)
c3=cycle(words[:,:3]);c5=cycle(words)
c=np.where(c3==c5,c5,0)
n=lambda m:int(np.unique(ix[m]).size)
print(json.dumps(dict(invalid_sessions=int((~valid).sum()),train=int(learn.sum()),test=int((~learn).sum()),train_sessions=n(learn),test_sessions=n(~learn),train_certificates=n(learn&(c!=0)),test_certificates=n(~learn&(c!=0)),train_final=n(learn&(c5!=0)),test_final=n(~learn&(c5!=0)),test_origins_with_certificate=int((~learn&(c!=0)).sum())),indent=2))
assert n(learn&(c!=0))<30,"Sufficient coverage: run preregistered fits as a separate step"
