import csv,gzip,json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200
from research.token_grammar.xauseparate_d1_764 import SUMS
from research.token_grammar.hiddenmass_gold_h1_1010 import make

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
grid=np.arange(1356998400,t.min(),D)
t=np.r_[grid,t]
source=Path('input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz')
h=sha256(); stamps=[]; returns=[]
with gzip.open(source,'rt',newline='') as f:
    assert next(f).strip()=='datetime_utc,open,high,low,close,volume'
    for line in f:
        ts=int(datetime.fromisoformat(line.split(',',1)[0]).timestamp())+H
        if ts>=END: break
        if ts<t.min()-4*D: continue
        _,o,_,_,c,_=next(csv.reader([line]))
        o,c=float(o),float(c)
        assert o>0 and c>0
        stamps.append(ts);returns.append(np.log(c/o)); h.update(line.encode())
assert h.hexdigest()=='6869c73282faed980fc222b7bb6d6343b00d285aae1a2a7e8ec94e70b29e1787'
ht=np.asarray(stamps); rr=np.asarray(returns)
assert (np.diff(ht)>0).all() and (ht%H==0).all() and ht.max()<END

btc=dict(zip(stamps,returns))
gold={}
for month,pin in SUMS.items():
    f=Path('exotic830')/(month+'.csv')
    assert sha256(f.read_bytes()).hexdigest()==pin
    holder={}
    with f.open(newline='') as feed:
        v=csv.reader(feed); assert next(v)==['timestamp','open','high','low','close']
        for ts,o,high,low,c in v:
            h0,minute=divmod(int(ts)//1000,H)
            assert minute%60==0 and (h0+1)*H<END
            holder.setdefault(h0,[]).append((minute//60,float(o),float(high)>float(low),float(c)))
    for h0,a in holder.items():
        if [z[0] for z in a]==list(range(60)) and any(z[2] for z in a[-5:]):
            gold[(h0+1)*H]=np.log(a[-1][3]/a[0][1])
out={}
split=int(np.datetime64('2017','s').astype(int))
for length,guard in [(21,H),(7,7*H)]:
    rows=[];dates=[]
    for close in t:
        end=int(close)-D-guard
        grid=list(range(end-(length-1)*H,end+1,H))
        if all(j in btc and j in gold and j-D in gold for j in grid):
            rows.append([[btc[j],gold[j],gold[j-D]] for j in grid]);dates.append(close)
    ot={}
    if rows:
        a=np.array(rows).reshape(-1,7,3)
        _,cuts=make(a[:,:,0],a[:,:,1],a[:,:,2])
        c=np.stack(cuts,axis=1).reshape(len(dates),length//7,3)
        active=(c>0).any(1)
        for key,m in dict(TRAIN=np.array(dates)<split-20*D,MONITOR=np.array(dates)>=split).items():
            ot[key]={"N":int(m.sum()),"active":active[m].sum(0).tolist(),"common":int(active[m].all(1).sum()),
            "displaced":int(((c[m,:,0]>0)&(c[m,:,1]>0)&(c[m,:,0]!=c[m,:,1])).any(1).sum())}
    out[length]=ot
print(json.dumps(dict(prefix_sha=h.hexdigest(),gold_hours=len(gold),panels=out)))

