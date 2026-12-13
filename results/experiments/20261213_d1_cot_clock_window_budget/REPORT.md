# J+1 — Une fenêtre COT peut couvrir des erreurs, pas encore les reconnaître

TWIN **54,521 %**, 1 826 origines historiques. Le diagnostic n’utilise aucun chiffre de position ni date réelle de publication. Les fenêtres sont une **hypothèse de calendrier**, optimiste : même présence chaque semaine, y compris les semaines sans COT BTC disponible.

| Fenêtre nominale UTC | Origines | Erreurs TWIN, hausses / baisses | Plafond avec corrections parfaites | Part *pondérée* à corriger sans tort pour faire 60 % |
|---|---:|---:|---:|---:|
| Samedi | 261 | 113 / 20 | 61,455 % | 79,02 % |
| Samedi–dimanche | 522 | 208 / 46 | 67,829 % | 41,17 % |
| Samedi–lundi | 783 | 265 / 109 | 74,465 % | 27,47 % |

Tous les autres points de départ donnent entre 60,225 et 61,455 % pour une journée, entre 66,734 et 67,927 % pour deux, entre 73,285 et 74,478 % pour trois. L’espace de correction ne distingue donc pas le calendrier COT d’un masque hebdomadaire quelconque. Les erreurs sont fortement asymétriques dans la fenêtre d’une seule journée ; ne pas assimiler nombre brut d’erreurs et gain équilibré. Modèle causal non testé, aucune réserve ouverte.

**Suite falsifiable :** remplacer le calendrier nominal par le calendrier d’éditions vérifié, restreindre au support CME disponible, opposer âge seul et état de positions à même masque, puis vérifier par édition/blocs temporels. Le résultat ne préjuge pas de l’intérêt du contenu.

[Protocole préalable](PROTOCOL.md), version `cad91eb460ffa3db1a002f049f343267b3db0c66`.

```python
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and (np.diff(t)==86400).all() and (t%86400==0).all()
assert t.max()<int(np.datetime64('2022','s').astype(int))
assert set(y)=={0,1}
wd=(t//86400-1+3)%7
y=y.astype(bool);err=(q>p)!=y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
b=w[~err].sum();assert abs(b-.54521)<1e-5
for width in (1,2,3):
    all_days={}
    for start in range(7):
        m=(wd-start)%7 < width
        e=m&err
        gain=float(w[e].sum())
        all_days[start]=dict(origins=int(m.sum()),up_err=int((e&y).sum()),down_err=int((e&~y).sum()),ceiling=b+gain,need=(.60-b)/gain)
    print(json.dumps(dict(width=width,baseline=b,saturday=all_days[5],all_start_min=min(x['ceiling'] for x in all_days.values()),all_start_max=max(x['ceiling'] for x in all_days.values()))))
```
