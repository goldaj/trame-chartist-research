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

assert np.all(i>=2) and np.all(dt[i]-dt[i-2]==2*DAY)

def paths(k,valid):
    m=len(k)
    B=np.zeros((m,4),int);last=np.zeros(m,int);switched=np.zeros(m,bool)
    states=[]
    for j in range(24):
        B[np.arange(m),k[:,j]]+=valid[:,j]
        a,b,c,d=B.T; det=a*d-b*c
        st=np.where(abs(det)>B.sum(1),np.sign(det),0)
        switched|=last*st<0; nz=st!=0;last[nz]=st[nz]
        states.append(st)
    states=np.stack(states,axis=1)
    return np.c_[B/24,states[:,-1]],np.c_[states.mean(1),states[:,-8:].mean(1)-states[:,:8].mean(1)],switched
def feature(x,v,i):
    a=np.sign(np.diff(np.c_[x[i-1,-1],x[i]],axis=1))
    b=np.sign(np.diff(np.c_[v[i-1,-1],v[i]],axis=1))
    k=2*(a>0)+(b>0); valid=(a!=0)&(b!=0)
    s,r,cl=paths(k,valid)
    order=np.arange(24)*5%24
    q,u,_=paths(k[:,order],valid[:,order])
    assert np.array_equal(s,q)
    return s,r,u,cl
common,act,ctl,closing=feature(x,vv,i)
xf=x.copy();vf=vv.copy()
xf[i[-1]+1]*=17;vf[i[-1]+1]*=23
assert all(np.array_equal(a,b) for a,b in zip((common,act,ctl,closing),feature(xf,vf,i)))
f=tw.encode(dt,x,i,vv)['additive']
X=dict(twin=f,base=np.c_[f,common],full=np.c_[f,common,act],permuted=np.c_[f,common,ctl])
out=[]; refs=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*DAY;ev=(when>=a)&(when<b)
    assert when[tr].max()+20*DAY<when[ev].min()
    out.append((when[ev],y[ev],np.full(ev.sum(),y[tr].mean()),closing[ev]))
    arr={k:ridge(v[tr],v[ev],y[tr]) for k,v in X.items()}
    v=X['full']; mm=v[ev].copy(); mm[:,-2:]=v[tr,-2:].mean(axis=0)
    arr['masked']=ridge(v[tr],mm,y[tr])
    refs.append(arr)
t,y,s,closed=map(np.concatenate,zip(*out))
pred={k:np.concatenate([a[k] for a in refs]) for k in refs[0]}
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for a,b in [(t,z['t']),(y,z['y']),(s,z['prior']),(pred['twin'],z['additive'])]:
        assert np.array_equal(a,b)
_,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); inds=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[inds].sum(axis=1) for i in (0,1)])
assert np.all(den)
z=pred['twin']>s
def paired(a,b):
    h=(a>s)==y; v=(b>s)==y
    delta=h.astype(int)-v
    x=np.array([np.bincount(g,weights=delta*(y==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(x/den).mean(axis=0),[.025,.975]).tolist()
def stats(v):
    c=v>s
    f=c!=z
    return dict(ba=float(np.mean([np.mean((c[y==k]==y[y==k])) for k in (0,1)])*100),
      brier=float(np.mean((v-y)**2)),flips=int(f.sum()),closed_repairs=int((f&closed&(c==y)).sum()),closed_harms=int((f&closed&(c!=y)).sum()),
      repairs_harms=[[int((f&(y==k)&(c==y)).sum()),int((f&(y==k)&(c!=y)).sum())] for k in (0,1)])
assert closed.sum()==15
flip=(pred['full']>s)!=(pred['masked']>s)
print(json.dumps(dict(n=len(y),closed=int(closed.sum()),fixed_mask_flips=int(flip.sum()),fixed_mask_open=int((flip&~closed).sum()),
  arms={k:stats(v) for k,v in pred.items()},comparison={k:paired(pred['full'],pred[k]) for k in ('base','masked','permuted','twin')}),sort_keys=True))
