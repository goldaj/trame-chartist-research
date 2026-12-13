from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json
import numpy as np
from research.s3r_d1 import twin as tw
from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_exotic.orbit import ridge
from research.s3r_exotic.dr8 import files,SOURCE

P=files(Path('input'),'H1')[0]
assert sha256(P.read_bytes()).hexdigest()==SOURCE
cut=int(np.datetime64('2022-01-01','s').astype(int))
t=[]; v=[]; c=[]
with gzip.open(P,'rt',encoding='utf-8',newline='') as f:
    rows=csv.reader(f)
    assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rows:
        if row[0][:4]>='2022':break
        q=int(datetime.fromisoformat(row[0]).timestamp())
        assert row[0].endswith('+00:00') and q%3600==0 and (not t or t[-1]<q)
        t.append(q);c.append(float(row[4]));v.append(float(row[5]))
dt,x=daily(np.asarray(t),np.asarray(c)); vt,vv=daily(np.asarray(t),np.asarray(v))
assert np.array_equal(dt,vt) and np.all(x>0) and np.all(vv>=0)
i=cohort(dt); i=i[dt[i+1]<cut]
when=dt[i+1]
y=x[i+1,-1]>x[i,-1]
def encode(ret,vol):
    w=ret.reshape(-1,4,6);z=vol.reshape(-1,4,6)
    w=w/np.maximum(np.abs(w).sum(2,keepdims=True),1e-12)
    z=z/np.maximum(z.sum(2,keepdims=True),1e-12)
    def area(a,b):
        x=a.cumsum(2)-a;v=b.cumsum(2)-b
        return (x*b-v*a).sum(2)/2
    rw,rz=np.roll(w,3,2),np.roll(z,3,2)
    assert np.array_equal(np.sort(rw,2),np.sort(w,2)) and np.array_equal(np.sort(rz,2),np.sort(z,2))
    assert np.max(np.abs(rw.sum(2)-w.sum(2)))<1e-14 and np.max(np.abs(rz.sum(2)-z.sum(2)))<1e-14
    flat=np.broadcast_to(z.mean(2,keepdims=True),z.shape)
    dv=z-flat
    time_area=area(w,flat); res=area(w,dv); resrot=area(w,np.roll(dv,3,2))
    raw=area(w,z)
    assert np.max(np.abs(raw-time_area-res))<1e-14
    return w.sum(2),raw,area(rw,rz),time_area,res,resrot
gen=np.random.default_rng(20261213)
a,b,c,_,_,_=encode(gen.integers(-2,3,(100,24)),gen.integers(1,9,(100,24)))
assert np.max(np.abs(np.c_[np.ones(100),a,c]@np.linalg.lstsq(np.c_[np.ones(100),a,c],b,rcond=None)[0]-b))>0.01
assert np.all(dt[i]-dt[i-1]==DAY)
def inputs(x):
    return encode(np.diff(np.log(np.c_[x[i-1,-1],x[i]]),axis=1),vv[i])
a,real,ctrl,ta,v,vr=inputs(x)
future=x.copy();future[i[-1]+1]*=17
assert all(np.array_equal(u,v) for u,v in zip(inputs(future),(a,real,ctrl,ta,v,vr)))
base=tw.encode(dt,x,i,vv)['additive']
X=dict(TWIN=base,margins=np.c_[base,a],real=np.c_[base,a,real],rotated=np.c_[base,a,ctrl],time=np.c_[base,a,ta],volume=np.c_[base,a,ta,v],volume_rotated=np.c_[base,a,ta,vr])
def replay():
    out={k:[] for k in X}; ix=[]; pp=[]
    for yr in range(2017,2022):
        beg,end=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        tr=when<beg-20*DAY;ev=(when>=beg)&(when<end)
        assert when[tr].max()+20*DAY<when[ev].min()
        for k,v in X.items():out[k].append(ridge(v[tr],v[ev],y[tr]))
        pp.append(np.full(ev.sum(),y[tr].mean()));ix.append(np.flatnonzero(ev))
    return {k:np.concatenate(v) for k,v in out.items()},np.concatenate(pp),np.concatenate(ix)
q,p,ix=replay();q2,p2,ix2=replay();assert np.array_equal(p,p2) and all(np.array_equal(z,q2[k]) for k,z in q.items())
t,yy=when[ix],y[ix]
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for aa,b in [(t,z['t']),(yy,z['y']),(p,z['prior']),(q['TWIN'],z['additive'])]:assert np.array_equal(aa,b)
assert len(t)==1826
ref=q['TWIN']>p
def stats(v):
    c=v>p;fl=c!=ref
    return dict(ba=float((c[yy].mean()+(~c[~yy]).mean())/2),brier=float(np.mean((v-yy)**2)),repair=int((fl&(c==yy)).sum()),harm=int((fl&(c!=yy)).sum()))
print(json.dumps(dict(n=len(yy),distinct=int((np.max(np.abs(real[ix]-ctrl[ix]),1)>1e-10).sum()),models={k:stats(v) for k,v in q.items()},changed_volume_control=int(((q['volume']>p)!=(q['volume_rotated']>p)).sum()),changed_real_control=int(((q['real']>p)!=(q['rotated']>p)).sum())),sort_keys=True))
