import csv, io, json, zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(p) as z:t,y,prior,cut=(z[k] for k in ('t','y','prior','cut'))
assert len(t)==43800 and max(t)<int(np.datetime64('2022','s').astype(int))
o=t-3600
m=o.astype('datetime64[s]').astype('datetime64[M]').astype(int)
sel=m%12==10
o,y,prior,cut,m=(x[sel] for x in (o,y,prior,cut,m))
years=m//12+1970
data=[];pins={}
for yr in range(2017,2022):
    p=Path('binance_minute_5')/f'BTCUSDT-1m-{yr}-11.zip'
    a=p.read_bytes();s=sha256(a).hexdigest()
    assert s==p.with_suffix('.zip.CHECKSUM').read_text().split()[0]
    pins[p.name]=s
    with zipfile.ZipFile(io.BytesIO(a)) as z:
        assert len(z.namelist())==1
        g=np.array(list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))),float)
    assert g.shape[1]==12 and (g[:,0]%60000==0).all() and (g[:,6]==g[:,0]+59999).all()
    assert (g[:,9]>=0).all() and (g[:,9]<=g[:,5]).all()
    assert (g[:,0].astype('datetime64[ms]').astype('datetime64[M]')==np.datetime64(f'{yr}-11')).all()
    data.append(g)
g=np.concatenate(data);dt=g[:,0].astype(np.int64)//1000+60
assert (np.diff(dt)>0).all()
want=o[:,None]-300-np.arange(29,-1,-1)*60
assert (want[:,-1]+300==o).all()
ix=np.minimum(np.searchsorted(dt,want),len(dt)-1)
a=g[ix]
v=a[:,:,5].reshape(-1,2,15).sum(2)
n=a[:,:,8].reshape(-1,2,15).sum(2)
b=a[:,:,9].reshape(-1,2,15).sum(2)
ok=(dt[ix]==want).all(1)&(v>0).all(1)&(n>0).all(1)
a,v,n,b,y,prior,cut,o,years=(x[ok] for x in (a,v,n,b,y,prior,cut,o,years))
assert (a[:,:,[1,2,3,4]]>0).all()
x=np.c_[np.log(a[:,-1,4]/a[:,0,1]),np.log(a[:,:,2].max(1)/a[:,:,3].min(1)),np.log1p(v.sum(1)),np.log1p(n.sum(1)),2*b.sum(1)/v.sum(1)-1]
f=2*b/v-1; s=np.log(v/n)
u=f[:,1]-f[:,0];w=s[:,1]-s[:,0]
non_order=np.c_[x,abs(u),abs(w),u*w]
order=np.c_[non_order,u,w]
tr=years<2019; test=~tr
out={'cut':cut[test]>prior[test]}
for name,z in {'aggr':x,'non_order':non_order,'order':order}.items():
    mu=z[tr].mean(0);sd=np.maximum(z[tr].std(0),.001)
    a=np.clip((z[tr]-mu)/sd,-6,6);b=np.clip((z[test]-mu)/sd,-6,6)
    coef=np.linalg.solve(a.T@a/len(a)+.1*np.eye(a.shape[1]),a.T@(y[tr]-cut[tr])/len(a))
    out[name]=np.clip(cut[test]+.5*b@coef,0,1)>prior[test]
y=y[test].astype(bool);yr=years[test];o=o[test];blocks=[]
for k in (2019,2020,2021):
    ix=np.flatnonzero(yr==k)
    b=(o[ix]//86400%100000-o[ix].min()//86400%100000)//2
    blocks.append([ix[b==i] for i in np.unique(b)])
def ba(q,idx):
    a=y[idx]; b=q[idx]
    return (b[a].mean()+(~b[~a]).mean())/2
idx=np.arange(len(y));rng=np.random.default_rng(20261213);delta={k:[] for k in out if k!='cut'};delta['order_vs_non_order']=[]
for j in range(1500):
    ix=np.concatenate([b[i] for b in blocks for i in rng.integers(len(b),size=len(b))])
    c=ba(out['cut'],ix)
    for k in out:
        if k!='cut':delta[k].append(ba(out[k],ix)-c)
    delta['order_vs_non_order'].append(ba(out['order'],ix)-ba(out['non_order'],ix))
print(json.dumps(dict(train=int(tr.sum()),test=len(y),cohorts={int(k):int((yr==k).sum()) for k in np.unique(yr)},block_counts=[len(b) for b in blocks],sha256=pins,ba={k:ba(v,idx) for k,v in out.items()},by_year={int(k):{n:ba(v,idx[yr==k]) for n,v in out.items()} for k in np.unique(yr)},ci_diff={k:np.quantile(v,[.025,.975]).tolist() for k,v in delta.items()},changes={k:int((v!=out['cut']).sum()) for k,v in out.items()}),indent=2))
