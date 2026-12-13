# H+1 — Même directement sur CUT, les pauses typées ne gagnent pas

Pour tester le signal sans entraîner de socle supplémentaire, on ajoute la correction des pauses minute directement à CUT (43 800 origines, TRAIN 25 371 heures hors plis). Garde 5 min, mêmes dates et seuil, absence de minute rejetée. Les associations nulles laissent la décision exacte de CUT.

| Variante | BA sur les mêmes heures |
|---|---:|
| CUT | **55,714 %** |
| Deux types, association réelle | 55,609 % |
| Deux types, ordre des durées inversé | 55,698 % |
| Plat négocié seul | 55,636 % |
| Volume nul seul | 55,662 % |

Le candidat principal cède **−0,106 point** à CUT, IC 95 % par mois **[−0,204 ; −0,010]**. 202 corrections (89 baisses, 113 hausses), 246 torts (152 baisses, 94 hausses). Face au placebo, **−0,090 point [−0,207 ; +0,024]**. Le léger mieux du test au socle statique ne passe donc pas cette variante plus directe, ni le [transfert J+1](../20261213_d1_typed_minute_pause/REPORT.md). Écarter cette famille sur la cohorte plutôt que réutiliser les mêmes résultats pour choisir des paramètres.

[Protocole avant score](PROTOCOL.md), version `d6e7b4c522964f99170402f368f78e6a1f26d922`. Aucune réserve ni ordre, aucun prix ou décision individuelle publié.

```python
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
ts=array('q'); ss=array('b'); vv=array('b')
for year in range(2013,2022):
    with gzip.open(root/f'BTCUSD_bitstamp_1min_{year}.csv.gz','rt') as f:
        rd=csv.reader(f);assert next(rd)[:6]==['datetime_utc','open','high','low','close','volume']
        for row in rd:
            z=int(datetime.fromisoformat(row[0]).timestamp())+60
            if z>=END:break
            assert row[0].endswith('+00:00') and z%60==0 and (not ts or z>ts[-1])
            o,c,v=float(row[1]),float(row[4]),float(row[5])
            assert min(o,c)>0 and v>=0
            ts.append(z);ss.append(((c>o)-(c<o)) if v else 0);vv.append(int(v>0))
ts=np.asarray(ts);ss=np.asarray(ss); vv=np.asarray(vv,dtype=bool)
def cls(s,v):
    a=np.flatnonzero(s); v=np.asarray(v,dtype=bool); n=len(s)
    absent=(~v).cumsum(); flat=(v&(s==0)).cumsum()
    lengths=np.c_[np.diff(absent[a]),np.diff(flat[a])]
    sign=s[a[:-1]]
    assert (lengths>=0).all() and np.array_equal(lengths.sum(1),np.diff(a)-1)
    masses=lengths.sum(0); denom=np.maximum(masses,1)
    real=(sign@lengths)/denom; reverse=(sign@lengths[::-1])/denom
    return np.r_[s[:n//2].mean(),s[n//2:].mean(),masses/n,
        (a[0] if a.size else n)/n,(n-1-a[-1] if a.size else 0)/n,real,reverse]
assert np.array_equal(cls(np.array([1,0,0,-1,0,1]),[1,0,1,1,1,1])[6:],[1,0,-1,0])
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
    w,valid=pull(ts,ss,t[ids]-H-300); vs,_=pull(ts,vv,t[ids]-H-300);out.append(np.array([cls(x,v) for x,v in zip(w,vs)]));masks.append(valid)
X=np.concatenate(out);ok=np.concatenate(masks)
train=(t<b['t'].min()-20*H)&ok; ev=np.arange(len(t))>=len(a['t']); matched=ev&ok
assert train.sum()>10000 and matched.sum()>30000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'cut':base}
res=y[train]-q[train]
for tag,k in [('real',[6,7]),('reversed',[8,9]),('zero',[6]),('flat',[7])]:
    a=X[train][:,k]; spread=np.maximum(1e-8,a.std(0));v=a/spread
    beta=np.linalg.solve(v.T@v/len(v)+.1*np.eye(len(k)),v.T@res/len(v))
    z=X[matched][:,k];score=baseline.copy();score[ok[ev]]+=.5*(z/spread)@beta
    pred[tag]=np.clip(score,0,1)>p[ev]
    assert np.array_equal(pred[tag][ok[ev]][(z==0).all(1)],base[ok[ev]][(z==0).all(1)])
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),byclass=[{'correct':int(((delta==1)&(yy==k)).sum()),'harm':int(((delta==-1)&(yy==k)).sum())} for k in (0,1)],ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}
print(json.dumps(dict(n=len(yy),res=res,marginal=contrast(pred['real'],pred['reversed'])),sort_keys=True))
```
