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
with np.load(p) as z:t,ybook,pbook,qbook=[z[k] for k in ('t','y','prior','additive')]
monitor_t=t.copy()
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
grid=np.arange(1356998400,t.min(),D)
t=np.r_[grid,t]
source=Path('input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz')
h=sha256(); stamps=[]; returns=[]; closes=[]
with gzip.open(source,'rt',newline='') as f:
    assert next(f).strip()=='datetime_utc,open,high,low,close,volume'
    for line in f:
        ts=int(datetime.fromisoformat(line.split(',',1)[0]).timestamp())+H
        if ts>=END: break
        if ts<t.min()-4*D: continue
        _,o,_,_,c,_=next(csv.reader([line]))
        o,c=float(o),float(c)
        assert o>0 and c>0
        stamps.append(ts);returns.append(np.log(c/o)); closes.append(c); h.update(line.encode())
assert h.hexdigest()=='6869c73282faed980fc222b7bb6d6343b00d285aae1a2a7e8ec94e70b29e1787'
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

closemap=dict(zip(stamps,closes))
complete=np.array(sorted(j for j in gold if all(j-i*H in gold for i in (0,1,2))))
def word(origin,lag):
    cut=origin-H-lag
    ix=np.searchsorted(complete,cut,side='right')-1
    if ix<0:return None
    j=complete[ix]; age=origin-lag-j
    if not H<=age<=3*D:return None
    return (j,age,sum(gold[j-i*H] for i in (0,1,2)))
def sg(s): return int(np.sign(s)) if abs(s)>1e-12 else 0
res=[]; tg=[]; gids=[]; yraw=[]
for end in t:
    origin=int(end)-D
    obs=word(origin,0); lag=word(origin,D)
    b=[int(origin)-(i+1)*H for i in range(3)]
    if obs is None or lag is None or not all(i in btc for i in b):continue
    if int(end) not in closemap or origin not in closemap:continue
    g,age,gv=obs
    assert g<=origin-H and lag[0]<=origin-D-H
    week=(origin//D+3)%7
    res.append([np.sin(2*np.pi*week/7),np.cos(2*np.pi*week/7),age/(3*D),sg(sum(btc[i] for i in b)),sg(gv),sg(lag[2])])
    tg.append(int(end)); gids.append(int(g));yraw.append(closemap[int(end)]>closemap[origin])
X=np.asarray(res); tg=np.asarray(tg); gids=np.asarray(gids); yraw=np.asarray(yraw)
S=int(np.datetime64('2017','s').astype(int))
train=tg<S-20*D; meet=np.isin(monitor_t,tg)&(monitor_t>=S)
ev=np.isin(tg,monitor_t[meet]); assert ev.sum()==meet.sum()
report=dict(train=int(train.sum()),monitor=int(meet.sum()),train_distinct=len(set(gids[train])),monitor_distinct=len(set(gids[ev])),
    fullN=len(monitor_t),gold_hours=len(gold),fit=False)
if train.sum()<60 or meet.sum()<60 or len(set(gids[train]))<40:
    print(json.dumps(report));raise SystemExit
assert np.array_equal(tg[ev],monitor_t[meet])
# Native OOF archive retains its original labels; check that TRAIN derivation uses the same convention.
assert np.array_equal(yraw[ev],ybook[meet])
_,inv,cnt=np.unique(gids[train],return_inverse=True,return_counts=True)
w=1/cnt[inv]; w/=w.sum()
yy=ybook.astype(bool); base=qbook>pbook; pred={'twin':base}
for tag, ix in dict(socle=[0,1,2,3],gold=[0,1,2,3,4],lag=[0,1,2,3,5]).items():
    tr=X[train][:,ix]; mu=w@tr; sd=np.maximum(1e-8,np.sqrt(w@((tr-mu)**2))); u=(tr-mu)/sd
    target=yraw[train].astype(float); target-=w@target
    beta=np.linalg.solve((u*w[:,None]).T@u+.1*np.eye(len(ix)),u.T@(w*target))
    s=qbook.copy(); s[meet]=np.clip(s[meet]+.5*((X[ev][:,ix]-mu)/sd)@beta,0,1)
    pred[tag]=s>pbook
_,g=np.unique(monitor_t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),byclass=[{'correct':int(((delta==1)&(yy==k)).sum()),'harm':int(((delta==-1)&(yy==k)).sum())} for k in (0,1)],ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[meet],yy[meet]),**contrast(d,base)) for k,d in pred.items()}
print(json.dumps(dict(**(report|{'fit':True}),res=res,vsbase=contrast(pred['gold'],pred['socle']))))

