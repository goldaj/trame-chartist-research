# H+1 — Le découpage imbriqué change les décisions sans dépasser CUT

Le prototype [GRAM ±2/±3](../20261213_gram_punctuation_stream/REPORT.md) a été rejoué sur les vraies bougies minute Bitstamp : **25 371 heures TRAIN hors plis, 43 800 origines MONITOR communes** (2017–21). Fin de fenêtre 5 minutes avant l’origine ; aucune bougie réservée. Même seuil annuel et même cible que CUT.

| Bras | Précision directionnelle équilibrée |
|---|---:|
| CUT | **55,714 %** |
| Signes statiques par demi-fenêtre | 55,476 % |
| + comptes et résidus des deux parseurs | 55,523 % |
| + instant de clôture ±2 | 55,495 % |
| + instant de clôture ±3 (principal) | 55,517 % |
| + signes des deux clôtures | 55,492 % |

Le second instant corrige **30** décisions et en dégrade **20** par rapport au premier seul, **+0,021 point**, IC apparié mensuel **[−0,013 ; +0,059]**. Face à CUT : **−0,197 point [−0,352 ; −0,044]**, 607 corrections et 659 erreurs nouvelles. La capacité de différencier des mots dans la fixture ne se transforme pas ici en avantage global, même en tenant compte du petit écart local nominal.

[Protocole avant fit](PROTOCOL.md), version `0d6249733cfff6183231abfcd887a75bfc9251ea`. Code ci-dessous : exécuter depuis la racine avec `PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar` et les trois variables de parallélisme à 1. Contrôles de préfixe, manque vs zéro et empreintes d'entrée validés. Un rejeu exécuté ; aucun prix ou résultat individuel publié. Aucun autre repère comparé sur support commun, aucun usage de la réserve 2022–26.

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
_,g=np.unique(t[ev].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def ba(d,z):return float((d[z].mean()+(~d[~z]).mean())/2)
def contrast(d,b):
    delta=(d==yy).astype(int)-(b==yy).astype(int)
    s=np.array([np.bincount(g,weights=(yy==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(correct=int((delta==1).sum()),harm=int((delta==-1).sum()),ci=np.quantile((s/den).mean(axis=0),[.025,.975]).tolist())
res={k:dict(pooled=ba(d,yy),matched=ba(d[ok[ev]],yy[ok[ev]]),**contrast(d,base)) for k,d in pred.items()}
print(json.dumps(dict(train=int(train.sum()),matched=int(matched.sum()),n=len(yy),res=res,
                      marginal=contrast(pred['both_time'],pred['first'])),sort_keys=True))
```
