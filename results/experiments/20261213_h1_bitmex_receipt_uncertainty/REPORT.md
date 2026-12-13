# H+1 — Un âge de cotation ne garantit pas son signe disponible

Dans la fixture de [protocole](PROTOCOL.md), la dernière cotation par temps de marché vaut +. Sur les **64** calendriers de réception, le dernier état accessible vaut **+ dans 28** et **− dans 36**. Ces fréquences sont un comptage combinatoire, pas des probabilités de latence réelle. Le filtre publie donc « indéterminé », et ne transforme pas cette absence de certitude en signe nul. Le témoin à trois signes + conserve + ; ajouter un signe opposé au même timestamp préserve l’ambiguïté ; aucun suffixe futur ne change le verdict. Contrôles exacts exécutés ci-dessous.

Le cache complet 2016 n’est pas présent dans le cloud. Le préfixe reste disponible ; une tentative distincte de récupération du suffixe par requête Range a expiré après 17 s, donc aucune recomposition de l’empreinte ni application aux cotations. Même après récupération, ce test de robustesse à une latence supposée ne prouverait pas une horloge historique de réception. Ne pas relancer à l’identique ; reprendre seulement si une archive déjà disponible ou une trace indépendante qualifiée change l’état. Le calcul n’a lu aucune cible BTC ni période réservée.

```python
from itertools import product

def possible(events,t,L):
    past=[(s,v) for s,v in events if s<=t]
    known=[s for s,v in past if s<=t-L]
    assert known
    return {v for s,v in past if s>=max(known)}

def exact(events,t,L):
    signs=[]
    for rates in product(range(L+1),repeat=len(events)):
        received=[(s,v) for (s,v),d in zip(events,rates) if s+d<=t]
        last=max(s for s,v in received)
        signs.extend(v for s,v in received if s==last)
    return signs

base=[(0,1),(3,-1),(5,1)]
for e in [base,[(s,1) for s,v in base],base+[(5,-1)]]:
    x=exact(e,5,3); assert set(x)==possible(e,5,3)
    assert possible(e,5,3)==possible(e+[(6,-1)],5,3)
print(exact(base,5,3).count(1), exact(base,5,3).count(-1))
```
