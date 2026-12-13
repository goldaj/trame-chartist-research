from pathlib import Path
from hashlib import sha256
from datetime import datetime
import csv,gzip,json
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY
from research.s3r_exotic.dr8 import files,SOURCE

P=files(Path('input'),'H1')[0]
assert sha256(P.read_bytes()).hexdigest()==SOURCE
cut=int(np.datetime64('2017-01-01','s').astype(int))
t=[]; v=[]; c=[]
with gzip.open(P,'rt',encoding='utf-8',newline='') as f:
    rows=csv.reader(f)
    assert next(rows)[:6]==['datetime_utc','open','high','low','close','volume']
    for row in rows:
        if row[0][:4]>='2017':break
        q=int(datetime.fromisoformat(row[0]).timestamp())
        assert row[0].endswith('+00:00') and q%3600==0 and (not t or t[-1]<q)
        t.append(q);c.append(float(row[4]));v.append(float(row[5]))
dt,x=daily(np.asarray(t),np.asarray(c)); vt,vv=daily(np.asarray(t),np.asarray(v))
assert np.array_equal(dt,vt) and np.all(x>0) and np.all(vv>=0)
i=cohort(dt); i=i[dt[i+1]<cut]
when=dt[i+1]
y=x[i+1,-1]>x[i,-1]
amp=abs(np.log(x[i+1,-1]/x[i,-1]))
base_close=x[:,-1]
past=np.column_stack([base_close[i-j]>base_close[i-j-1] for j in (2,1,0)])
assert np.array_equal(past[:,2],base_close[i]>base_close[i-1])
key=past.astype(int)@np.array([4,2,1])
def match(table,tr,ev):
    q=y[tr].mean()
    num=np.bincount(table[tr],weights=y[tr],minlength=8)
    den=np.bincount(table[tr],minlength=8)
    return (num[table[ev]]+32*q)/(den[table[ev]]+32)
m=when.astype('datetime64[s]').astype('datetime64[M]')
out=[]
for a in np.unique(m):
    b=int(a.astype('datetime64[s]').astype(int))
    tr=when<b-20*DAY;ev=m==a
    if tr.sum()<365:continue
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],match(key,tr,ev),np.full(ev.sum(),y[tr].mean())))
date,p,prior=(np.concatenate(s) for s in zip(*out))
assert len(date)==1402 and len(out)==46 and max(date)<cut
with np.load('tmp-valid-pre2017-oof/a.npz') as z:
    proof=sha256()
    for k in ('t','y','repere','candidat','prior','amplitude'):
        proof.update(k.encode());proof.update(z[k].tobytes())
    assert proof.hexdigest()=='b13942a3d2134c1e3d1fa0dfc6bb7e2d84eded94b8c9d9f985b0160dceb016fe'
    assert np.array_equal(date,z['t']) and np.array_equal(prior,z['prior'])
    base=z['repere']>prior
# The diagnostics below do not use Y, future magnitude, or any result of the switches.
bound=int(np.datetime64('2015-01-01','s').astype(int))
early=date<bound-20*DAY
late=date>=bound
j=np.searchsorted(when,date)
assert np.array_equal(when[j],date) and np.all(dt[i[j]]==date-DAY)
amp=np.abs(np.log(base_close[i[j]]/base_close[i[j]-1]))
with np.load('tmp-valid-pre2017-oof/a.npz') as o:
    r0=o['repere']; Y=o['y']; conf=np.abs(r0-prior)
d=(p>prior)!=base
# Freeze router using only early realised outcomes.
def gate(x,labels):
    allow=np.zeros(len(date),bool)
    info=[]
    ppos=labels[early].mean()
    for b in (False,True):
        orient=d&(base==b)
        q=ppos if not b else 1-ppos
        split=x is not None and b
        high=(x>np.median(x[orient&early])) if split else np.zeros(len(date),bool)
        for state in range(2 if split else 1):
            cell=orient&(high==state)
            fit=cell&early
            n=fit.sum()
            rights=((labels!=base)&fit).sum()
            grade=(rights+32*q)/(n+32)
            info.append([int(b),int(state),int(n),bool(grade>q)])
            if grade>q:allow|=cell
    return allow,info

def select(allow):
    counts=[0,0]; action=[0,0]; use=np.zeros(len(date),bool)
    for k in np.flatnonzero(late&d):
        j=int(base[k])
        counts[j]+=1
        if allow[k] and action[j]<counts[j]//4:
            use[k]=True
            action[j]+=1
        assert action[j]<=counts[j]//4
    return use
names=dict(amplitude=amp,confidence=conf,orientation=None)
arms={'twin':r0[late],'word':p[late]}
fitinfo={}
for n,x in names.items():
    u,info=gate(x,Y)
    yy=Y.copy(); yy[~early]=~yy[~early]
    assert np.array_equal(u,gate(x,yy)[0])
    arms[n]=np.where(select(u),p,r0)[late]
    fitinfo[n]=info
z=base[late]; y=Y[late]; s=prior[late]
_,g=np.unique(date[late].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(1247); inds=rng.integers(g.max()+1,size=(2500,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[inds].sum(axis=1) for i in (0,1)])
assert np.all(den)
def paired(a,b):
    h=(a>s)==y; v=(b>s)==y
    delta=h.astype(int)-v
    x=np.array([np.bincount(g,weights=delta*(y==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(x/den).mean(axis=0),[.025,.975]).tolist()
def stats(v):
    c=v>s
    f=c!=z
    return dict(ba=float(np.mean([np.mean((c[y==k]==y[y==k])) for k in (0,1)])*100),
      brier=float(np.mean((v-y)**2)),flips=int(f.sum()),
      repairs_harms=[[int((f&(y==k)&(c==y)).sum()),int((f&(y==k)&(c!=y)).sum())] for k in (0,1)],
      ci_vs_ref=paired(v,arms['twin']))
print(json.dumps(dict(pre=int(early.sum()),late=int(late.sum()),disputes=int((late&d).sum()),fit=fitinfo,
   arms={k:stats(v) for k,v in arms.items()},matched_ci=paired(arms['amplitude'],arms['confidence'])),sort_keys=True))
