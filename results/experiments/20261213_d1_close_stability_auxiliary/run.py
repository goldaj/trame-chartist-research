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

assert np.all(dt[i]-dt[i-1]==DAY)

def all_consistent(x,i,y):
    signs=x[i+1,-4:,None]>x[i,None,-4:]
    ok=(signs==y[:,None,None]).all(axis=(1,2))
    assert signs.shape==(len(i),4,4) and np.array_equal(signs[:,-1,-1],y)
    return ok
stable=all_consistent(x,i,y)
f=tw.encode(dt,x,i,vv)['additive']
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
year=when.astype('datetime64[s]').astype('datetime64[Y]').astype(int)
def replay():
    out={x:[] for x in ('TWIN','binary','auxiliary','placebo')}
    ix=[]; pri=[]
    for yr in range(2017,2022):
        beg,end=[int(np.datetime64(str(v),'s').astype(int)) for v in (yr,yr+1)]
        tr=when<beg-20*DAY;ev=(when>=beg)&(when<end)
        assert when[tr].max()+20*DAY<when[ev].min()
        ii=np.flatnonzero(tr)
        st=stable[ii].copy(); back=st.copy()
        for k in np.unique(year[tr]):
            for h in (0,1):
                m=(year[ii]==k)&(y[ii]==h)
                back[m]=np.roll(st[m],17)
                assert back[m].sum()==st[m].sum()
        assert np.any(back!=st)
        norm=StandardScaler().fit(f[tr])
        a,b=norm.transform(f[tr]),norm.transform(f[ev])
        for k,z in [('binary',y[tr].astype(int)),('auxiliary',2*y[tr].astype(int)+st),('placebo',2*y[tr].astype(int)+back)]:
            mdl=LogisticRegression(C=1,solver='lbfgs',max_iter=1000,tol=1e-10).fit(a,z)
            assert max(mdl.n_iter_)<1000
            x=mdl.predict_proba(b)
            out[k].append(x[:,mdl.classes_>=(1 if k=='binary' else 2)].sum(1))
        out['TWIN'].append(ridge(f[tr],f[ev],y[tr]))
        ix.append(np.flatnonzero(ev));pri.append(np.full(ev.sum(),y[tr].mean()))
    return {k:np.concatenate(v) for k,v in out.items()},np.concatenate(pri),np.concatenate(ix)
q,p,ix=replay();q2,p2,ix2=replay();assert np.array_equal(ix,ix2) and all(np.array_equal(v,q2[k]) for k,v in q.items())
t,yy=when[ix],y[ix]
assert len(t)==1826
pool=Path('daily39/private_predictions.npz')
assert sha256(pool.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(pool) as z:
    for v,w in [(t,z['t']),(yy,z['y']),(p,z['prior']),(q['TWIN'],z['additive'])]:assert np.array_equal(v,w)
ref=q['TWIN']>p
def stat(v):
    d=v>p;fl=d!=ref
    return dict(ba=float((d[yy].mean()+(~d[~yy]).mean())/2),brier=float(np.mean((v-yy)**2)),repair=int((fl&(d==yy)).sum()),harm=int((fl&(d!=yy)).sum()))
_,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213);idx=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==i)[idx].sum(axis=1) for i in [0,1]])
def ci(k):
    z=((q['auxiliary']>p)==yy).astype(int)-((q[k]>p)==yy).astype(int)
    d=np.array([np.bincount(g,weights=z*(yy==i))[idx].sum(axis=1) for i in [0,1]])
    return np.quantile((d/den).mean(0),[.025,.975]).tolist()
print(json.dumps(dict(n=len(yy),models={k:stat(v) for k,v in q.items()},paired={k:ci(k) for k in ('TWIN','binary','placebo')}),sort_keys=True))
