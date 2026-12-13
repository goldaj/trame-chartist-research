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
import csv,io,zipfile
files=sorted(Path('crossvenue02').glob('BTCUSDT-1h-*.zip'))
assert len(files)==53
points=[];pins={};rejected=0
for f in files:
    assert '2017-08'<=f.stem[-7:]<='2021-12'
    b=f.read_bytes();s=sha256(b).hexdigest()
    assert s==f.with_suffix('.zip.CHECKSUM').read_text().split()[0]
    pins[f.name]=s
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        a=np.array(list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))),float)
    assert a.shape[1]==12
    ok=(a[:,0]%3600000==0)&(a[:,6]-a[:,0]==3599999)&(a[:,5]>0)&(a[:,9]>=0)&(a[:,9]<=a[:,5])&(a[:,1]>0)&(a[:,4]>0)
    rejected+=int((~ok).sum())
    points.append(a[ok])
b=np.concatenate(points)
st=b[:,0].astype(np.int64)//1000+3600
assert (np.diff(st)>0).all()
want=o[:,None]-np.arange(24,0,-1)*H
ix=np.minimum(np.searchsorted(st,want),len(st)-1)
ok=(st[ix]==want).all(1)
b=b[ix[ok]]
t,y,p,q=[x[ok] for x in (t,y,p,q)]
vol=b[:,:,5];net=2*b[:,:,9]-vol
body=np.log(b[:,:,4]/b[:,:,1])
v=vol.sum(1);sig=net.sum(1)
base=np.c_[body.mean(1),abs(body).mean(1),np.log1p(v),sig/v]
order=np.arange(len(t));a=np.argmax(abs(net),axis=1);k=np.argmax(vol,axis=1)
def feat(ix):
    remain=sig-net[order,ix]
    return np.c_[base,remain/v,(np.sign(sig)!=np.sign(remain)).astype(int)]
f,g=feat(a),feat(k)
assert np.all(np.abs(net[order,a])>=np.abs(net[order,k]))
diff_remove=int((a!=k).sum())
yr=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970;learn=yr<2019
arms={'base':base,'signed':f,'volume':g}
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
stat=dict(pins=pins,rejected_hours=rejected,pattern_sign_survives=int((f[:,5]==0).sum()),different_removal=diff_remove,train=int(learn.sum()),monitor=len(yy),ba={k:metric(v,ids) for k,v in dec.items()},brier={k:float(np.mean((v-yy)**2)) for k,v in qq.items()},change_vs_volume=int((dec['signed']!=dec['volume']).sum()),change_vs_twin=int((dec['signed']!=dec['twin']).sum()),by_year={int(k):{n:metric(v,ids[yr==k]) for n,v in dec.items()} for k in np.unique(yr)})
random=np.random.default_rng(20261213);out=[]
for it in range(1500):
    i=np.concatenate([b[j] for b in blocks for j in random.integers(len(b),size=len(b))])
    a=metric(dec['signed'],i);out.append([a-metric(dec[k],i) for k in ('twin','volume','base')])
stat['ci95']=np.quantile(out,[.025,.975],axis=0).T.tolist()
print(json.dumps(stat,indent=2))
