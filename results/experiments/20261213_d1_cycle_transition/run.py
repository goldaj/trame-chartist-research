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
def dist(a):
    s=np.stack([(a[:,:,j]>a[:,:,l]).mean(1)*2-1 for j,l in [(0,1),(1,2),(2,0)]],axis=1)
    ok=np.all(np.diff(np.sort(a,axis=2),axis=2)!=0,axis=(1,2))
    return np.where(ok,np.maximum(s.min(1),-s.max(1)),0)
b=dist(words[:,:3]);f5=dist(words);s=dist(words[:,2:])
N=lambda m:int(np.unique(ix[m]).size)
def transition(a):
    return (a<0)&(f5>0),(a>0)&(f5<0)
form,drop=transition(b);form_s,drop_s=transition(s)
stat=dict(train=int(learn.sum()),monitor=int((~learn).sum()),counts_train=[N(learn&z) for z in [form,drop,form_s,drop_s]],counts_monitor=[N((~learn)&z) for z in [form,drop,form_s,drop_s]],guard=N(learn&(form|drop)),invalid_sessions=int((~valid).sum()))
if stat['guard']>=30:
    a=np.c_[obs-k[ix],words.mean(1)]
    f0=np.c_[a,f5]
    arms={'means':a,'final':f0,'prefix':np.c_[f0,f5-b,form,drop],'suffix':np.c_[f0,f5-s,form_s,drop_s]}
    qq={'twin':q[~learn]}
    for name,x in arms.items():
        av=x[learn].mean(0);sd=np.maximum(x[learn].std(0),.001)
        u=np.clip((x[learn]-av)/sd,-6,6);v=np.clip((x[~learn]-av)/sd,-6,6)
        coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[learn]-q[learn])/len(u))
        qq[name]=np.clip(q[~learn]+.5*v@coef,0,1)
    yy=y[~learn].astype(bool);pp=p[~learn];yr=t[~learn].astype('datetime64[s]').astype('datetime64[Y]').astype(int)
    ids=np.arange(len(yy));blocks=[]
    for year in np.unique(yr):
        a=ids[yr==year];blocks.append([a[i:i+14] for i in range(0,len(a),14)])
    dec={k:x>pp for k,x in qq.items()}
    def metric(d,i):
        return (d[i][yy[i]].mean()+(~d[i][~yy[i]]).mean())/2
    stat.update(ba={k:metric(v,ids) for k,v in dec.items()},brier={k:float(np.mean((v-yy)**2)) for k,v in qq.items()})
    random=np.random.default_rng(20261213);out=[]
    for it in range(1500):
        i=np.concatenate([b[j] for b in blocks for j in random.integers(len(b),size=len(b))])
        a=metric(dec['prefix'],i);out.append([a-metric(dec[k],i) for k in ('twin','suffix')])
    stat['ci95']=np.quantile(out,[.025,.975],axis=0).tolist()
print(json.dumps(stat,indent=2))
