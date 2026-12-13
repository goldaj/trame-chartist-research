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
want=o[:,None]-np.arange(23,-1,-1)*H
ix=np.searchsorted(ht,want);assert (ht[ix]==want).all() and (want[:,-1]==o).all()
arr=hx[ix];assert (arr[:,:,4].sum(1)>0).all()
vol=arr[:,:,4];body=np.log(arr[:,:,3]/arr[:,:,0])
time=np.broadcast_to(np.arange(12,24),(len(t),12))
activity=np.sort(np.argsort(-vol,axis=1,kind='stable')[:,:12],axis=1)
assert np.all(np.diff(activity)>0)
def feat(ix):
    a=np.take_along_axis(body,ix,axis=1);v=np.take_along_axis(vol,ix,axis=1)
    return np.c_[a.mean(1),abs(a).mean(1),v.sum(1)/vol.sum(1),a[:,6:].mean(1)-a[:,:6].mean(1)]
xt,xv=feat(time),feat(activity)
assert np.all(xv[:,2]>=xt[:,2]-1e-12)
assert np.allclose(feat(time)[:,:3],feat(time[:,::-1])[:,:3])
assert np.allclose(feat(time)[:,3],-feat(time[:,::-1])[:,3])
year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970;learn=year<2019
arms={'time':xt,'volume':xv,'time_no_order':xt[:,:3],'volume_no_order':xv[:,:3]}
qq={'twin':q[~learn]}
for name,x in arms.items():
    av=x[learn].mean(0);sd=np.maximum(x[learn].std(0),.001)
    u=np.clip((x[learn]-av)/sd,-6,6);v=np.clip((x[~learn]-av)/sd,-6,6)
    coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[learn]-q[learn])/len(u))
    qq[name]=np.clip(q[~learn]+.5*v@coef,0,1)
yy=y[~learn].astype(bool);pp=p[~learn];yr=t[~learn].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
ids=np.arange(len(yy));blocks=[]
for year in np.unique(yr):
    a=ids[yr==year];blocks.append([a[i:i+14] for i in range(0,len(a),14)])
dec={k:x>pp for k,x in qq.items()}
def metric(d,i):
    return (d[i][yy[i]].mean()+(~d[i][~yy[i]]).mean())/2
stat=dict(intersection_median=float(np.median((activity>=12).sum(1))),share_top_median=float(np.median(xv[:,2])),share_late_median=float(np.median(xt[:,2])),train=int(learn.sum()),monitor=len(yy),ba={k:metric(v,ids) for k,v in dec.items()},brier={k:float(np.mean((v-yy)**2)) for k,v in qq.items()},change_vs_time=int((dec['volume']!=dec['time']).sum()),change_vs_twin=int((dec['volume']!=dec['twin']).sum()),by_year={int(k):{n:metric(v,ids[yr==k]) for n,v in dec.items()} for k in np.unique(yr)})
random=np.random.default_rng(20261213);out=[]
for it in range(1500):
    i=np.concatenate([b[j] for b in blocks for j in random.integers(len(b),size=len(b))])
    a=metric(dec['volume'],i);out.append([a-metric(dec[k],i) for k in ('twin','time','volume_no_order')])
stat['ci95']=np.quantile(out,[.025,.975],axis=0).T.tolist()
print(json.dumps(stat,indent=2))
