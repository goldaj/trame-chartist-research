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
amp=abs(np.log(x[i+1,-1]/x[i,-1]))
f=tw.encode(dt,x,i,vv)
m=when.astype('datetime64[s]').astype('datetime64[M]')

past=np.column_stack([x[i-j,-1]>x[i-j-1,-1] for j in (2,1,0)])
key=past.astype(int)@np.array([4,2,1])
pastamp=abs(np.log(x[i,-1]/x[i-1,-1]))
out=[]
for a in np.unique(m):
    b=int(a.astype('datetime64[s]').astype(int))
    tr=when<b-20*DAY;ev=m==a
    if tr.sum()<365:continue
    assert when[tr].max()+20*DAY<when[ev].min()
    q=y[tr].mean()
    num=np.bincount(key[tr],weights=y[tr],minlength=8)
    den=np.bincount(key[tr],minlength=8)
    w=(num[key[ev]]+32*q)/(den[key[ev]]+32)
    r=ridge(f['additive'][tr],f['additive'][ev],y[tr])
    out.append((when[ev],y[ev],r,w,np.full(ev.sum(),q),pastamp[ev]))
date,Y,r0,p,prior,amp=(np.concatenate(s) for s in zip(*out))
assert np.all(np.diff(date)==DAY) and date.max()<cut
o=datetime.fromisoformat('2017-01-01T00:00:00+00:00').timestamp()
b=datetime.fromisoformat('2015-01-01T00:00:00+00:00').timestamp()
early=date<b-20*DAY
internal=(date>=b)&(date<o)
late=date>=o
assert early.sum()==651 and internal.sum()==731
with np.load('tmp-valid-pre2017-oof/a.npz') as z:
    assert np.array_equal(date[date<o],z['t'])
    assert np.array_equal(r0[date<o],z['repere'])
    assert np.array_equal(prior[date<o],z['prior'])
base=r0>prior
conf=abs(r0-prior)
d=(p>prior)!=base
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

def select(allow, window):
    counts=[0,0]; action=[0,0]; use=np.zeros(len(date),bool)
    for k in np.flatnonzero(window&d):
        j=int(base[k])
        counts[j]+=1
        if allow[k] and action[j]<counts[j]//4:
            use[k]=True
            action[j]+=1
        assert action[j]<=counts[j]//4
    return use

def ba(h,y):
    return float(100*np.mean([np.mean(h[y==j]==y[y==j]) for j in (0,1)]))
for name,x1,expected in [('amplitude',amp,49.511),('confidence',conf,48.684)]:
    allow,_=gate(x1,Y)
    yy=Y.copy(); yy[~early]=~yy[~early]
    assert np.array_equal(allow,gate(x1,yy)[0])
    uu=select(allow,internal)
    v=np.where(uu,p,r0)>prior
    assert uu.sum()==46 and abs(ba(v[internal],Y[internal])-expected)<.001
print(json.dumps({'internal':'46 interventions chaque bras et scores reproduits'},sort_keys=True),flush=True)
arms={'monthly':r0[late],'word':p[late]}
with np.load('daily39/private_predictions.npz') as z:
    assert sha256(Path('daily39/private_predictions.npz').read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    assert np.array_equal(date[late],z['t']) and np.array_equal(Y[late],z['y'])

assert len(r0[late])==1826
for name,x1 in [('amplitude',amp),('confidence',conf)]:
    allow,_=gate(x1,Y)
    u=select(allow,late)
    arms[name]=np.where(u,p,r0)[late]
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
      ci_vs_ref=paired(v,arms['monthly']))

yr=date[late].astype('datetime64[s]').astype('datetime64[Y]')
print(json.dumps(dict(n=int(late.sum()),disputes=int((late&d).sum()),first=str(yr[0]),last=str(yr[-1]),arms={k:stats(v) for k,v in arms.items()},
    yearly_flips={k:[int(np.sum((v>s)!=z,where=yr==a)) for a in np.unique(yr)] for k,v in arms.items()},
    matched_ci=paired(arms['amplitude'],arms['confidence'])),sort_keys=True))
