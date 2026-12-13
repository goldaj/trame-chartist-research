# J+1 — Le seul COT micro serait trop tardif pour franchir 60 % de façon crédible

Sur les **1 826 jours** du repère TWIN (**54,521 %**), une utilisation quotidienne à partir de la première présence TFF directement qualifiée, le 22 mai 2021 sous la garde nominale, ne couvre que **223 jours**. Le plafond rétrospectif avec correction parfaite des **101 erreurs** sur ces jours (42 baisses, 59 hausses) est **60,013 %**. Il faudrait capter **99,77 %** du poids de ces erreurs sans créer d’erreur. Une seule correction manquée suffit à repasser sous 60 %. L’admissibilité est ici généreuse : pas de preuve de disponibilité pour chaque date.

| Support optimiste, le reste garde TWIN | Jours | Plafond |
|---|---:|---:|
| Tous les jours depuis le lancement CME micro, sans délai TFF | 242 | 60,360 % |
| Tous les jours depuis le 22 mai | 223 | 60,013 % |
| Samedi nominal seulement, depuis le 22 mai | 32 | 55,283 % |
| Premier jour nominal corrigé pour Juneteenth | 32 | 55,224 % |

Le changement de jour Juneteenth retire une erreur de baisse hypothétiquement corrigeable et le jour rétabli n’en ajoute aucune. Le 3 mai est volontairement un témoin de couverture irréaliste, pas une date admissible. Ces bornes concernent **ce seul bloc de données et ces cibles**, pas un modèle avec d’autres sources ou un test prospectif. À combiner avec le standard CME historiquement disponible, ou à tester comme apport marginal local. Aucune valeur COT, aucun fit, aucune lecture de réserve.

[Protocole avant calcul](PROTOCOL.md), version `14eecb0e0fc90b88605dd010a3b3195e01ff76d1` · [Horloge Juneteenth](../20261213_world_cot_juneteenth_quarantine/REPORT.md).

```python
import numpy as np,json
from pathlib import Path
from hashlib import sha256
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<1640995200
assert set(y)=={0,1}
td=(t//D-1).astype('datetime64[D]'); wd=(t//D-1+3)%7
y=y.astype(bool);e=(q>p)!=y
w=np.where(y,.5/y.sum(),.5/(~y).sum());base=w[~e].sum()
s=td>=np.datetime64('2021-05-22')
no_late=~np.isin(td,np.arange('2021-06-19','2021-06-22',dtype='datetime64[D]'))
for title,k in dict(continuous=s,launch_optimistic=td>=np.datetime64('2021-05-03'),
                   saturday=s&(wd==5),saturday_quarantine=s&(wd==5)&no_late,
                   first_day_shifted=(s&(wd==5)&no_late)|(td==np.datetime64('2021-06-22'))).items():
    z=e&k;gain=w[z].sum()
    print(json.dumps(dict(name=title,n=int(k.sum()),by_class=[int((z&(y==i)).sum()) for i in [0,1]],base=base,
                          ceiling=base+gain,need=(.60-base)/gain),sort_keys=True))
```
