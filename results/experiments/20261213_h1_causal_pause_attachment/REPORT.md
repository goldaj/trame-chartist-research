# H+1 — Le signal des pauses fait mieux que son placebo, sans battre CUT

Sur **43 800 origines** Bitstamp communes, 34 597 comportent une pause intérieure close et **25 853** distinguent les mesures réelle et inversée. Cela contraste avec seulement quatre fenêtres en corps horaires du [test J+1](../20261213_d1_pause_attachment/REPORT.md). TRAIN avant 2017 : 25 371 heures. Le socle statique est réutilisé à l’identique dans les deux bras, et le test vérifie qu’un champ nul ne peut changer sa décision.

| Bras | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Socle fixe | 55,473 % |
| Même socle + durée inversée | 55,493 % |
| Même socle + association réelle | 55,559 % |

Face au placebo : **+0,066 point** ([−0,023 ; +0,158]), 238 corrections/208 dégradations ; face au socle : **+0,085 point** ([−0,004 ; +0,174]). Face à CUT : **−0,156 point** ([−0,330 ; +0,012]). Les trois intervalles incluent zéro. La nouvelle contribution corrige 145 hausses pour 95 dégradations et 112 baisses pour 123 dégradations par rapport au socle ; le système complet ne résout pas la forte asymétrie contre CUT (697 corrections en hausse, 4 en baisse ; 719 erreurs ajoutées en baisse).

Ne pas présenter une minute plate comme un intervalle sans transactions. La suite utile, si le motif est poursuivi, est de distinguer les deux types de zéro sur les mêmes fenêtres et d’ajouter ces mesures conditionnellement plutôt que de réajuster le socle. Aucun ordre, prix ou résultat par origine publié ; pas de réserve lue.

[Protocole avant score](PROTOCOL.md), version `bcf5f0f85b3e8ba7e7c42cf86df7980e20655844`.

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
def features(w):
    a=np.flatnonzero(w); n=len(w)
    head=int(a[0]) if a.size else n
    tail=n-1-int(a[-1]) if a.size else 0
    z=np.diff(a)-1;total=int(z.sum())
    s=w[a[:-1]]
    return [w[:30].mean(),w[30:].mean(),total/n,z.max(initial=0)/n,head/n,tail/n,
            s@z/max(1,total),s@z[::-1]/max(1,total)]
toy=np.zeros(60,dtype=int);toy[[2,5,6]]=[1,-1,1]
v=features(toy);assert v[6:]==[1,-1] and features(-toy)[6:]==[-1,1]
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
    w,valid=pull(ts,ss,t[ids]-H-300);out.append(np.array([features(word) for word in w]));masks.append(valid)
X=np.concatenate(out);ok=np.concatenate(masks)
train=(t<b['t'].min()-20*H)&ok; ev=np.arange(len(t))>=len(a['t']); matched=ev&ok
assert train.sum()>10000 and matched.sum()>30000
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'cut':base}
tr=X[train,:6]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
res=y[train]-q[train]
beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(res-res.mean())/len(u))
stat_raw=baseline.copy();stat_raw[ok[ev]]+=.5*((X[matched,:6]-mu)/sd)@beta
pred['static']=np.clip(stat_raw,0,1)>p[ev]
for tag,k in [('real',6),('reversed',7)]:
    spread=max(1e-8,X[train,k].std()); v=X[train,k]/spread
    beta_o=(v@(res-u@beta)/len(v))/(np.mean(v**2)+.1)
    z=X[matched,k];score=stat_raw.copy();score[ok[ev]]+=.5*z/spread*beta_o
    pred[tag]=np.clip(score,0,1)>p[ev]
    assert np.array_equal(pred[tag][ok[ev]][z==0],pred['static'][ok[ev]][z==0])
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
print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
    distinct=int((X[matched,6]!=X[matched,7]).sum()),emission=int((X[matched,2]>0).sum()),
    marginal=contrast(pred['real'],pred['reversed']),increment=contrast(pred['real'],pred['static'])),sort_keys=True))
```
