# J+1 — Les pauses minute sont observables, mais ne battent ni le placebo ni TWIN

Les **1 096** mêmes origines BTC 2019–21 reçoivent toutes une prévision, 727 jours de TRAIN et trois jours de purge. L’ajout typé ne modifie pas les paramètres statiques déjà gelés et utilise la dernière fenêtre minute close avec 1 h de garde.

| Variante | BA sur les mêmes jours |
|---|---:|
| TWIN | **55,103 %** |
| Socle fixe uniquement | 51,682 % |
| Socle + deux types, association réelle | 51,017 % |
| Socle + deux types, durées inversées | 53,000 % |
| Socle + volume nul seulement, réel | 51,068 % |
| Socle + plat négocié seulement, réel | 51,763 % |

Réel − inversé **−1,983 point** (IC95 % par mois **[−4,512 ; +0,637]**) : 60 corrections, 81 torts. Contre TWIN, **−4,086 points [−6,364 ; −1,667]**, 95 corrections, 149 torts ; réel perd chacune des trois années. Il corrige davantage de baisses (69) qu’il n’en dégrade (28), mais dégrade 121 hausses pour 26 réparées. Direction du biais inverse du cas H+1 précédent : ne pas traiter le token comme un signal de signe stable d’un horizon à l’autre.

**Décision :** ne pas continuer à optimiser ces pauses à J+1 sur cette cohorte. La vérification négative est exploitable : on a retiré le problème de couverture, isolé l’ordre des durées et tenu le socle fixe, sans avantage sur le témoin. [Protocole avant score](PROTOCOL.md), version `6549618289884e443e9e6f07ccd740c8b0941f3c` · [Couverture](../20261213_d1_minute_pause_support/REPORT.md). Précontrôle UTC à trois dates passé. Aucun ordre ni accès à la réserve ; aucun prix ou résultat individuel publié.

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
p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
ts=array('q'); ss=array('b'); vv=array('b')
for year in range(2016,2022):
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
rows=[];valid=[]
for stamp in t:
    want=stamp-D-H-60*np.arange(1439,-1,-1)
    i=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    ok=(ts[i]==want).all(); assert want[-1]<stamp-D
    rows.append(cls(ss[i],vv[i]) if ok else np.zeros(10));valid.append(ok)
X=np.array(rows);ok=np.array(valid)
MON=int(np.datetime64('2019','s').astype(int))
ev=t>=MON;train=(t<MON-3*D)&ok;matched=ev&ok
assert train.sum()==727 and matched.sum()==1096
yy=y[ev].astype(bool); base=q[ev]>p[ev]; baseline=q[ev]
pred={'twin':base}
tr=X[train,:6]; mu=tr.mean(0);sd=np.maximum(1e-8,tr.std(0));u=(tr-mu)/sd
res=y[train]-q[train]
beta=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(res-res.mean())/len(u))
stat_raw=baseline.copy();stat_raw[ok[ev]]+=.5*((X[matched,:6]-mu)/sd)@beta
pred['static']=np.clip(stat_raw,0,1)>p[ev]
for tag,k in [('real',[6,7]),('reversed',[8,9]),('zero',[6]),('flat',[7])]:
    a=X[train][:,k]; spread=np.maximum(1e-8,a.std(0)); v=a/spread
    beta_o=np.linalg.solve(v.T@v/len(v)+.1*np.eye(len(k)), v.T@(res-u@beta)/len(v))
    z=X[matched][:,k];score=stat_raw.copy();score[ok[ev]]+=.5*(z/spread)@beta_o
    pred[tag]=np.clip(score,0,1)>p[ev]
    assert np.array_equal(pred[tag][ok[ev]][(z==0).all(1)],pred['static'][ok[ev]][(z==0).all(1)])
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
yrs=t[ev].astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for k,d in pred.items():res[k]['annual']=[ba(d[yrs==i],yy[yrs==i]) for i in [2019,2020,2021]]

print(json.dumps(dict(n=len(yy),res=res,marginal=contrast(pred['real'],pred['reversed']),increment=contrast(pred['real'],pred['static'])),sort_keys=True))
```
