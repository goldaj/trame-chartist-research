import csv,gzip,json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import validate_minute_sources
H=3600; END=1640995200; BEGIN=1609459200
root=Path('input')
p=root/'BTCUSD_bitstamp_1min_2021.csv.gz'
validate_minute_sources(root,Path('input-manifest.json'))
rep=Path('exotic54/private_predictions.npz')
assert sha256(rep.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(rep) as z:
    t,y,prior,cut=[z[k] for k in ('t','y','prior','cut')]
m=(t>=BEGIN)&(t<END)
t,y,prior,cut=[v[m] for v in (t,y,prior,cut)]
ts=[]; body=[]; vol=[]
with gzip.open(p,'rt') as f:
    rd=csv.reader(f)
    assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rd:
        tm=int(datetime.fromisoformat(row[0]).timestamp())+60
        if tm>=END:break
        assert tm>=(BEGIN+60) and (not ts or tm>ts[-1]) and tm%60==0 and row[0].endswith('+00:00')
        o,c,v=float(row[1]),float(row[4]),float(row[5])
        assert min(o,c)>0 and v>=0
        ts.append(tm);body.append(abs(np.log(c/o)));vol.append(v)
ts=np.array(ts); v=np.c_[body,vol]
def grab(ts,v,e):
    w=e[:,None]-np.arange(119,-1,-1)*60
    j=np.minimum(np.searchsorted(ts,w),len(ts)-1)
    return v[j],(ts[j]==w).all(axis=1)
assert grab(np.arange(1,122)*60,np.arange(1,122),np.array([7200]))[0][0,-1]==120
v2=np.arange(1,122);v2[-1]=2000
assert grab(np.arange(1,122)*60,v2,np.array([7200]))[0][0,-1]==120
assert not grab(np.delete(np.arange(1,122)*60,5),np.delete(v2,5),np.array([7200]))[1][0]
past,ok=grab(ts,v,t-H-300)
bins=np.quantile(past[:,:60,:],[.25,.5,.75],axis=1).transpose(1,0,2)
grades=(past[:,60:,None,:]>=bins[:,None,:,:]).sum(axis=2)
def first(w):
    f=[];best=(-1,-1);pa=fu=0
    for i,(a,b) in enumerate(w,1):
        a,b=int(a),int(b)
        if any(c>=a and d>=b for c,d in f): continue
        left=[(c,d) for c,d in f if not (a>=c and b>=d)]
        lost=len(f)-len(left)
        if a<=best[0] and b<=best[1] and lost>=2:
            if left and not pa:pa=i
            if not left and not fu:fu=i
        f=left+[(a,b)]
        best=max(a,best[0]),max(b,best[1])
        if best==(3,3) and f==[(3,3)]:break
    return pa,fu

assert first(np.array([[0,2],[1,1],[3,0],[1,2]]))==(4,0)
assert first(np.array([[0,2],[2,1],[3,0],[1,2]]))==(0,0)
out=np.zeros((len(t),3),dtype=int)
for j in np.flatnonzero(ok):
    g=grades[j]; out[j,:2]=first(g)
    out[j,2]=first(np.c_[g[:,0],g[(np.arange(60)*7)%60,1]])[0]
pa,fu,pe=out.T
P,F,E=pa>0,fu>0,pe>0
assert np.all(~P|ok) and np.all(t<END)
d=(cut>prior)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
print(json.dumps(dict(n=len(t),complete=int(ok.sum()),partial=int(P.sum()),integral=int(F.sum()),
    permuted=int(E.sum()),partial_both=int((P&E).sum()),moved=int((P&E&(pa!=pe)).sum()),
    median_partial=float(np.median(pa[P])) if P.any() else None,distinct_errors=int((~d&P&~E).sum()),
    errors=int((~d&P).sum()),base=float(sum(w*d)),perfect_bound=float(sum(w*(d|P)))),
    sort_keys=True))
