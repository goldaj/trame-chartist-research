import csv,gzip,json
from array import array
from datetime import datetime
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import validate_minute_sources
H=3600; END=1640995200
root=Path('input')
pins=validate_minute_sources(root,Path('input-manifest.json'))
old=Path('tmp-h1-cut-pre2017/a.npz'); modern=Path('exotic54/private_predictions.npz')
def archive(path):
    with np.load(path) as a:return {n:a[n] for n in ('t','y','prior','cut')}
a=archive(old);b=archive(modern)
h=sha256()
for k,v in a.items():h.update(k.encode());h.update(v.tobytes())
assert h.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
assert sha256(modern.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
assert len(b['t'])==43800 and a['t'].max()<b['t'].min() and b['t'].max()<END
keys=list(a); t,y,p,q=[np.r_[a[k],b[k]] for k in keys]
assert keys==['t','y','prior','cut'] and set(y)=={False,True}
ts=array('q'); ss=array('b')
for year in range(2013,2022):
    with gzip.open(root/f'BTCUSD_bitstamp_1min_{year}.csv.gz','rt') as f:
        rd=csv.reader(f);assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
        for row in rd:
            z=int(datetime.fromisoformat(row[0]).timestamp())+60
            if z>=END:break
            assert row[0].endswith('+00:00') and z%60==0 and (not ts or z>ts[-1])
            o,c,v=float(row[1]),float(row[4]),float(row[5])
            assert min(o,c)>0 and v>=0
            ts.append(z);ss.append(((c>o)-(c<o)) if v else 0)
ts=np.asarray(ts);ss=np.asarray(ss)
def encode(w):
    stat=[w[:,:30].mean(1),w[:,30:].mean(1),(w==0).mean(1)]
    count=[];times=[];last=[]
    for k in (2,3):
        residue=np.zeros(len(w)); n=np.zeros(len(w)); end=np.zeros(len(w)); s=np.zeros(len(w))
        for i,col in enumerate(w.T,1):
            residue+=col; hit=abs(residue)==k
            n+=hit; end[hit]=i/60; s[hit]=np.sign(residue[hit]);residue[hit]=0
        count.extend([n,residue]);times.append(end);last.append(s)
    return np.column_stack(stat+count+times+last)
toy=np.zeros((1,60),dtype=int);toy[0,:4]=[1,0,1,1]
z=encode(toy)[0];assert z[3:9].tolist()==[1,1,1,0,3/60,4/60]
def pull(time,s,end):
    want=end[:,None]-np.arange(59,-1,-1)*60
    j=np.minimum(np.searchsorted(time,want),len(time)-1)
    return s[j],(time[j]==want).all(1)
toy_t=np.arange(1,63)*60;toy_s=np.ones(62,dtype=int)
v,ok=pull(toy_t,toy_s,np.array([3600]));assert ok[0]
v2,ok2=pull(np.delete(toy_t,2),np.delete(toy_s,2),np.array([3600]));assert not ok2[0]
toy_s[-2:]=-1
assert np.array_equal(v,pull(toy_t,toy_s,np.array([3600]))[0])
out=[];masks=[]
for ids in np.array_split(np.arange(len(t)),max(1,len(t)//2048)):
    w,valid=pull(ts,ss,t[ids]-H-300);out.append(encode(w));masks.append(valid)
X=np.concatenate(out);ok=np.concatenate(masks)
train=(t<b['t'].min()-20*H)&ok; ev=np.arange(len(t))>=len(a['t']); matched=ev&ok
assert train.sum()>10000 and matched.sum()>30000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'cut':base}
for tag,d in dict(static=3,counts=7,first=8,both_time=9,also_sign=11).items():
    tr=X[train,:d]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
    target=y[train]-q[train]
    beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(d),u.T@(target-target.mean())/len(u))
    score=baseline.copy(); score[ok[ev]]=np.clip(score[ok[ev]]+.5*((X[matched,:d]-mu)/sd)@beta,0,1)
    pred[tag]=score>p[ev]
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.blindspotledger_h1_763 import old,NEW
stats=json.loads(Path('exotic763/a/metrics.json').read_text())
ref=None; vv=[]
for name,idx in {**old,**NEW}.items():
    f=Path(f'exotic{idx}/a/private_predictions.npz')
    assert sha256(f.read_bytes()).hexdigest()==stats['archive_sha256'][name]
    with np.load(f) as z:
        a=[z[k] for k in ('t','y','prior','base')]; x=z['cross']
    if ref is None:ref=a
    assert all(np.array_equal(k,v) for k,v in zip(ref,a))
    vv.append(x>a[2])
tm,ym,pm,qm=ref;ym=ym.astype(bool);bm=qm>pm;err=bm!=ym
assert tm.max()<int(np.datetime64('2022','s').astype(int))
assert len(tm)==43800 and (np.diff(tm)>0).all()
d=(np.array(vv)!=bm).sum(0)

assert np.array_equal(t[ev],tm) and np.array_equal(yy,ym)
assert np.array_equal(p[ev],pm) and np.array_equal(q[ev],qm) and np.array_equal(base,bm)
fixed=pred['both_time'];repair=err&(fixed==ym);harm=(~err)&(fixed!=ym); unique=repair&(d==0)
assert repair.sum()==607 and harm.sum()==659 and (err&(d==0)).sum()==15251
weight=np.where(ym,.5/ym.sum(),.5/(~ym).sum())
years=tm.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
def counts(sel):
    return dict(correct=repair[sel].sum().item(),unique=unique[sel].sum().item(),harm=harm[sel].sum().item(),unique_mass=weight[unique&sel].sum().item())
print(json.dumps(dict(total=counts(np.ones(len(tm),bool)),by_class={i:counts(ym==i) for i in [0,1]},year={int(i):counts(years==i) for i in np.unique(years)},oracle_before=weight[(~err)|(d>0)].sum().item(),oracle_after=weight[(~err)|(d>0)|unique].sum().item()),sort_keys=True))
