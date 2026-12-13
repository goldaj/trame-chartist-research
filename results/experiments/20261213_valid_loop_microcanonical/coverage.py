import csv,gzip
from datetime import datetime
from pathlib import Path
from hashlib import sha256
import numpy as np
from itertools import product, pairwise
from collections import Counter
import json

C=((0,1),(1,2),(2,0))
def j(w):
    n=Counter(pairwise(w))
    currents=tuple(n[a,b]-n[b,a] for a,b in C)
    if w[0]==w[-1]:
        assert len(set(currents))==1
    return sum(currents)
def flags(w):
    return (j(w+(w[0],))!=0, w[-1]==w[0] and j(w)!=0,
            any(w[i]==w[-1] and j(w[i:])!=0 for i in range(len(w)-1)))
def first(w):
    out=[0,0,0]
    for i in range(2,len(w)+1):
        for k,b in enumerate(flags(w[:i])):
            if not out[k] and b: out[k]=i
    return tuple(out)

a=Path('input/BTCUSD_bitstamp_1min_2021.csv.gz')
b=Path('exotic54/private_predictions.npz')
assert sha256(a.read_bytes()).hexdigest()=='3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'
assert sha256(b.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
START=1609459200; END=1640995200
assert first((0,0,0,0,0,0,1,2))==(8,0,0)
assert first((0,0,0,0,0,1,2,0))==(7,8,8)
lut={w:first(w) for w in product(range(3),repeat=8)}
with np.load(b) as s:
    mask=(s['t']>=START)&(s['t']<END)
    t,y,p,q=[s[k][mask].ravel() for k in ('t','y','prior','cut')]
y=y.astype(bool); correct=(q>p)==y
assert len(y)==8760 and (np.diff(t)==3600).all()
data={}
last=0
with gzip.open(a,'rt') as f:
    rd=csv.reader(f)
    assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rd:
        ts=int(datetime.fromisoformat(row[0]).timestamp())+60
        if ts>=END: break
        assert ts>last and ts%60==0 and row[0].endswith('+00:00')
        last=ts
        o,c,v=map(float,(row[1],row[4],row[5]))
        data[ts]=1+(((c>o)-(c<o)) if v else 0)
perm=[0,4,2,6,1,5,3,7]
x=np.zeros((len(t),3),int); sh=x.copy(); ok=np.zeros(len(t),bool)
for i,last in enumerate(t-3600-300):
    w=tuple(data.get(z,-1) for z in range(int(last)-420,int(last)+1,60))
    if -1 not in w:
        ok[i]=True
        x[i]=lut[w]; sh[i]=lut[tuple(w[j] for j in perm)]
def key(w):
    return w[0],w[-1],*(w[1:-1].count(k) for k in range(3))
stats={}
den=Counter()
for word,a_ in lut.items():
    k=key(word)
    den[k]+=1
    stats.setdefault(k,np.zeros(3,int))
    stats[k]+=np.asarray(a_)>0
assert sum(den.values())==6561
actual=x>0
expected=np.zeros_like(x,float)
for i,last in enumerate(t-3600-300):
    if ok[i]:
        w=tuple(data[z] for z in range(int(last)-420,int(last)+1,60))
        k=key(w)
        expected[i]=stats[k]/den[k]
assert np.all((expected>=0)&(expected<=1))
out={'cohort':len(t),'eligible':int(ok.sum()),'cut_error_rate':float((~correct[ok]).mean()),'classes':len(den),'events':{}}
for j,c in enumerate('VRL'):
    va=actual[:,j]
    ve=expected[:,j]
    out['events'][c]=dict(observed=int(va.sum()),expected=float(ve.sum()),
                        observed_errors=int(va[~correct].sum()),expected_errors=float(ve[~correct].sum()),
                        observed_error_rate=float(va[~correct].sum()/va.sum()),expected_error_rate=float(ve[~correct].sum()/ve.sum()))
print(json.dumps(out,indent=2,sort_keys=True))
