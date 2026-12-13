# J+1 — Les pauses sont assez fréquentes à la minute pour un test réel

**Les 1 826 fenêtres D1** ont leurs 1 440 minutes complètes. Dans 1 815, une pause close contient un corps plat **négocié** (99,40 %). Dans 1 554, elle contient une minute de **volume nul enregistré** (85,10 %). L’association au signe précédent diffère du témoin à longueurs inversées dans **1 687** fenêtres pour les plats négociés (92,39 %) et **1 312** pour les zéros de volume (71,85 %), contre deux seulement avec des corps horaires indistincts dans le [test précédent](../20261213_d1_pause_attachment/REPORT.md).

| Année de l’origine UTC | Origines complètes | Différence avec témoin : zéro de volume | Différence avec témoin : plat négocié |
|---|---:|---:|---:|
| 2016* | 1 | 1 | 0 |
| 2017 | 365 | 320 | 360 |
| 2018 | 365 | 252 | 348 |
| 2019 | 365 | 282 | 342 |
| 2020 | 366 | 238 | 334 |
| 2021 | 364 | 219 | 303 |

`*` Le premier label de janvier 2017 a une origine le 31 décembre 2016. La couverture baisse en fin de période, surtout pour le zéro de volume (87,67 % des différences en 2017 contre 60,16 % en 2021). Les deux champs sont désormais éligibles à un vrai comparatif à socle gelé et mêmes jours ; ils ne sont pas un score ni des essais indépendants de la cible. Aucun y/prior/prévision TWIN importé, aucune réserve. Une première exécution a arrêté avant toute mesure sur une fixture dont la valeur attendue omettait le dernier champ ; corrigée et répliquée. Le précontrôle UTC local est passé.

[Protocole avant lecture](PROTOCOL.md), version `df75b49c247ab43422cace9de51bbe46b9c6b016`.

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
with np.load(p) as z:t=z['t']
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
    a=np.flatnonzero(s); v=np.asarray(v,dtype=bool)
    absent=(~v).cumsum(); flat=(v&(s==0)).cumsum()
    lengths=np.c_[np.diff(absent[a]),np.diff(flat[a])]
    sign=s[a[:-1]]
    assert (lengths>=0).all() and np.array_equal(lengths.sum(1),np.diff(a)-1)
    real=sign@lengths; reverse=sign@lengths[::-1]; masses=lengths.sum(0)
    return [int(x) for x in [*masses,*(real!=reverse),*real,*reverse]]
assert cls(np.array([1,0,0,-1,0,1]),[1,0,1,1,1,1])==[1,2,1,0,1,0,-1,0]
rows=[]
years=(t//D-1).astype('datetime64[D]').astype('datetime64[Y]').astype(int)+1970
for y,stamp in zip(years,t):
    want=stamp-D-H-60*np.arange(1439,-1,-1)
    i=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    assert want[-1]<stamp-D
    rows.append([y,0,0,0,0,0] if not (ts[i]==want).all() else [y,1,*cls(ss[i],vv[i])[:4]])
a=np.array(rows)
for y in [None,*range(2016,2022)]:
    b=a[a[:,0]==y] if y is not None else a
    print(json.dumps(dict(year=y if y is not None else 'all',origins=len(b),complete=int(b[:,1].sum()),no_volume=int((b[:,2]>0).sum()),flat_traded=int((b[:,3]>0).sum()),diff_zero=int(b[:,4].sum()),diff_flat=int(b[:,5].sum()))))
```
