from pathlib import Path
import sys
# Reference table constants and source validators from the immutable D1 funding assay.
fund=Path(sys.argv[7]).read_text()
assert '\nB,bp,bc=' in fund
exec(compile(fund.split('\nB,bp,bc=',1)[0],sys.argv[7],'exec'))
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
B,bp,bc=read_market(sys.argv[5],'BTCUSDT')
E,ep,ec=read_market(sys.argv[6],'ETHUSDT')
p=Path(sys.argv[8]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155'
b=np.load(p)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred)
t=b['t'];o=b['origin'];y=b['y'].astype(bool);p=b['pri'];q=b['base'];members=b['candidates']
assert np.array_equal(t,o+D) and len(t)==1826 and max(t)<END and np.all(o%D==0)
for k,x in [('t',t),('y',y),('prior',p),('additive',q)]:np.testing.assert_array_equal(j[k],x)
m=b['fold_start']!=0
assert np.all(b['fit_last_resolved'][m]==b['fit_max_target'][m]) and np.all(b['fit_max_target'][m]<b['fold_start'][m])
assert np.all(b['available'][m]<=o[m]) and np.all(b['feat_last'][m]<=o[m]-H)
def feature(o,b,e,delay=0):
    t=o*1000; slots=[t-step*STEP-delay*1000 for step in (3,2,1)]
    if not all(s in b and s in e for s in slots):return None
    assert all(max(b[s][0],e[s][0])+3600000<=t for s in slots)
    B=[float(b[s][1]) for s in slots]; E=[float(e[s][1]) for s in slots]
    Z=np.subtract(B,E)
    return [Z[-1],Z[-1]-Z[0],.5*np.mean(np.add(B,E))]
test=int(np.datetime64('2020-03-10','s').astype(int))
assert feature(test,B,E)==feature(test,{**B,test*1000:(test*1000,Decimal(100))},E)
F=[feature(int(k),B,E) for k in o];L=[feature(int(k),B,E,D) for k in o]
count=((members>p[None,:])!=(q>p)[None,:]).sum(0)
use=np.array([v is not None and w is not None for v,w in zip(F,L)])&(count>0)&(q!=p)&m
tr=use&(o>=1577836800)&(t<1609459200)
monitor=o>=1609459200;te=use&monitor
err=(q>p)!=y
out=dict(train=int(sum(tr)),train_fixes=int(sum(tr&err)),test=int(sum(te)),test_fixes=int(sum(te&err)),
    model_flippable_any_2021=int(sum(monitor&(count>0))),sha=b'7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155'.decode())
yy=y[monitor]
ww=np.where(yy,.5/sum(yy),.5/sum(~yy))
ee=err[monitor]
out['monitor_baseline_ba']=float(ww@~ee)
out['monitor_oracle_ba']=float(ww@(~ee|(te[monitor]&ee)))
if min(sum(tr&err),sum(tr&~err))>=15:
    assert max(t[tr])<min(o[te])
    base=np.c_[abs(logit(np.clip(q,1e-10,1-1e-10))-logit(p)),count]
    X=[base,np.c_[base,np.asarray([v or [np.nan]*3 for v in F])],np.c_[base,np.asarray([v or [np.nan]*3 for v in L])]]
    n=np.flatnonzero(monitor);ix=np.flatnonzero(te)
    assert np.array_equal(n[np.searchsorted(n,ix)],ix)
    arms=dict(TWIN=np.zeros(len(n)))
    cond={};switch=np.where(q>p,-1,1)
    for k,W in zip(['confidence','funding','lag'],X):
        sc=StandardScaler().fit(W[tr])
        lr=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(W[tr]),err[tr])
        prob=lr.predict_proba(sc.transform(W[te]))[:,1]
        z=np.zeros(len(n),dtype=int)
        z[np.searchsorted(n,ix)]=np.where(prob>.5,switch[te],0)
        arms[k]=z
        cond[k]=dict(brier=float(np.mean((prob-err[te])**2)),switches=int(sum(z!=0)))
    out['conditional']=cond
    out['scores']=measure(o[n],y[n],p[n],q[n],arms)
else:out['blocked']='Ensemble d’apprentissage conditionnel sous la limite fixée.'
print(json.dumps(out,indent=2))
