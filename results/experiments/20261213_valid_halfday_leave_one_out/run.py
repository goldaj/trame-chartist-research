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
assert np.all(dt[i]-dt[i-1]==DAY)
f=tw.encode(dt,x,i,vv)['additive']
x_future=x.copy(); x_future[i[-1]+1]*=17; assert np.array_equal(f,tw.encode(dt,x_future,i,vv)['additive'])
scale=np.maximum(np.abs(np.diff(np.log(np.c_[x[i-1,-1],x[i]]),axis=1)).sum(1),.0001)
u=np.log(x[i+1,11]/x[i,-1])/scale
v=np.log(x[i+1,-1]/x[i+1,11])/scale
assert np.array_equal(u+v>1e-12,y)
def learn(X,E,y):
    norm=np.maximum(1,X.std(axis=0));mean=X.mean(axis=0)
    a=np.c_[np.ones(len(X)),(X-mean)/norm]
    z=np.c_[np.ones(len(E)),(E-mean)/norm]
    fit=np.linalg.solve(a.T@a/len(a)+np.diag([0]+[.1]*X.shape[1]),a.T@y/len(a))
    return a@fit,z@fit
def leverage(X):
    a=np.c_[np.ones(len(X)),(X-X.mean(0))/np.maximum(1,X.std(0))]
    reg=len(X)*np.diag([0]+[.1]*X.shape[1])
    v=np.einsum('ij,ji->i',a,np.linalg.solve(a.T@a+reg,a.T))
    assert np.all((0<=v)&(v<1))
    return v
xx=np.array([[0,1],[9,0],[2,4],[1,8],[6,2]],float)
yy=np.array([1,4,0,9,2],float)
xxn=np.c_[np.ones(len(xx)),(xx-xx.mean(0))/np.maximum(1,xx.std(0))]
reg=len(xx)*np.diag([0,.1,.1])
w=xxn@np.linalg.solve(xxn.T@xxn+reg,xxn.T@yy)
loo=[]
for k in range(len(yy)):
    q=np.arange(len(yy))!=k
    loo.append(yy[k]-xxn[k]@np.linalg.solve(xxn[q].T@xxn[q]+reg,xxn[q].T@yy[q]))
assert np.max(np.abs(np.array(loo)-(yy-w)/(1-leverage(xx))))<1e-12
def prob(m,a,b):
    joint=1-np.searchsorted(np.sort(a+b),1e-12-m,side='right')/len(a)
    k=np.searchsorted(np.sort(b),1e-12-m[:,None]-a[None,:],side='right')
    ind=1-k.mean(1)/len(a)
    return joint,ind
mj,mw=prob(np.array([0.]),np.array([-2,1.]),np.array([-1,2.]))
assert mj[0]==.5 and mw[0]==.25
def replay():
    raw={k:[] for k in ('TWIN','joint','independent','increment','loo_joint','loo_independent','loo_increment')}
    pri=[];ix=[];co=[];err=0.; hats=[]
    for year in range(2017,2022):
        a,b=[int(np.datetime64(str(k),'s').astype(int)) for k in (year,year+1)]
        train=when<a-20*DAY;ev=(when>=a)&(when<b)
        assert when[train].max()+20*DAY<when[ev].min()
        fu,pu=learn(f[train],f[ev],u[train]);fv,pv=learn(f[train],f[ev],v[train])
        _,m=learn(f[train],f[ev],(u+v)[train])
        err=max(err,float(np.max(np.abs(pu+pv-m))));assert err<1e-11
        j,w=prob(pu+pv,u[train]-fu,v[train]-fv)
        q=ridge(f[train],f[ev],y[train])
        h=leverage(f[train]); hats.append([float(h.mean()),float(h.max())])
        ja,wa=prob(pu+pv,(u[train]-fu)/(1-h),(v[train]-fv)/(1-h))
        raw['loo_joint'].append(ja);raw['loo_independent'].append(wa)
        raw['loo_increment'].append(np.clip(q+.25*(ja-wa),0,1))
        raw['TWIN'].append(q);raw['joint'].append(j);raw['independent'].append(w);raw['increment'].append(np.clip(q+.25*(j-w),0,1))
        pri.append(np.full(ev.sum(),y[train].mean()));ix.append(np.flatnonzero(ev))
        co.append(float(np.corrcoef(u[train]-fu,v[train]-fv)[0,1]))
    z={k:np.concatenate(v) for k,v in raw.items()}
    return z,np.concatenate(ix),np.concatenate(pri),co,err,hats
z,ix,p,co,er,hats=replay();z2,ix2,p2,co2,er2,hats2=replay()
assert np.array_equal(ix,ix2) and np.array_equal(p,p2) and all(np.array_equal(z[k],z2[k]) for k in z)
t=when[ix];y=y[ix];q=z['TWIN']
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as a:
    for s,b in [(t,a['t']),(y,a['y']),(p,a['prior']),(q,a['additive'])]:assert np.array_equal(s,b)
ref=q>p
def stat(v):
    d=v>p;fl=d!=ref
    return dict(ba=float((d[y].mean()+(~d[~y]).mean())/2),brier=float(np.mean((v-y)**2)),repair=int((fl&(d==y)).sum()),harm=int((fl&(d!=y)).sum()))
_,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213);idx=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[idx].sum(axis=1) for i in [0,1]])
def ci(a,b):
    delta=((z[a]>p)==y).astype(int)-((z[b]>p)==y).astype(int)
    d=np.array([np.bincount(g,weights=delta*(y==i))[idx].sum(axis=1) for i in [0,1]])
    return np.quantile((d/den).mean(0),[.025,.975]).tolist()
print(json.dumps(dict(n=len(y),models={k:stat(v) for k,v in z.items()},paired=ci('joint','independent'),delta_vs_twin=ci('increment','TWIN'),co=co,hats=hats,loo_ci=ci('loo_increment','TWIN'),loo_vs_native={k:int(((z['loo_'+k]>p)!=(z[k]>p)).sum()) for k in ('joint','independent','increment')},linear_error=er,sign_disagreement=int(((z['joint']>p)!=(z['independent']>p)).sum())),sort_keys=True))
