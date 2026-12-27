# Synchronie des transitions multi-actifs J+1

Protocole [préenregistré](PROTOCOL.md) au commit `2feb7adda683b69a6edd8504ba096a56010dff54`. 64 ajustements, 256 fixtures exhaustives, deux exécutions identiques octet pour octet (SHA-256 du résultat natif `43c13c92b0365b88150168dc60ec4b18376fd75837bdc6edd8db5849aa2ad10a`). BTC/ETH/XRP/LTC/USD, sources natives Bitstamp 2018–21, dates et SHA-256 vérifiés, 361/365 origines première fenêtre, 726/731 seconde. Pas de prix individuels ni données de réserve.

| Cible/fenêtre | LAST | OWN-TRANS | PEER-SIGN | PEER-TRANS | PEER-COUNT | JOINT | JOINT-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,005 | 51,005 | 51,005 | 52,332 | 49,441 | 52,036 |
| ETH 2019 | 56,510 | 56,510 | 54,276 | 56,510 | 57,687 | 58,362 | 54,621 |
| XRP 2019 | 58,100 | 58,100 | 58,937 | 58,100 | 56,584 | 59,186 | 57,285 |
| LTC 2019 | 53,709 | 53,709 | 53,311 | 53,709 | 49,722 | 51,622 | 55,195 |
| BTC 2020/21 | 57,362 | 57,362 | 57,362 | 57,362 | 52,318 | 54,213 | 53,826 |
| ETH 2020/21 | 55,271 | 55,271 | 57,538 | 55,271 | 52,660 | 57,012 | 55,271 |
| XRP 2020/21 | 56,684 | 56,684 | 57,538 | 56,684 | 55,526 | 59,459 | 54,570 |
| LTC 2020/21 | 53,245 | 53,245 | 54,245 | 53,245 | 52,672 | 53,978 | 50,743 |

BA en %. **BTC 2020/21 :** les votes signe et transition des pairs divergent 389/731, transition des pairs vs propre 203/731, transition vs retard 366/731. Cependant OWN-TRANS, PEER-SIGN, PEER-TRANS et PEER-LAG ont tous zéro bascule contre LAST57,362 %. JOINT54,213 % (56 réparations/92 dégradations, borne−6,186 pp) ; PEER-COUNT52,318 %, JOINT-LAG53,826 %. Aucune preuve de gain. Même constat sur 2019.

**Autres actifs :** XRP JOINT 59,459 % contre LAST56,684 %, borne+0,880 pp, 62 réparations/42 dégradations ; bat JOINT-LAG (borne+2,908) mais pas PEER-SIGN (borne−0,844). Découverte exploratoire d'un rapport à tester sur dates indépendantes, pas une victoire contre tous témoins ni 60 %. 2019 XRP JOINT59,186 % vs LAST58,100 %, borne−0,703. ETH PEER-SIGN57,538 contre LAST55,271 %, borne+0,893, et fait mieux que JOINT descriptivement. LTC aucun gain établi. Les 3 tests OWN-TRANS/PEER-TRANS/PEER-LAG ont décisions identiques à LAST pour les huit couples. Le fractionnement du contexte induit des changements uniquement dans les variantes jointes ou dénombrées plus complexes, non transportés au BTC. Pas de promotion. Un token monde peut être distinct statistiquement sans modifier la décision ; il faut mesurer les bascules et leur utilité avant de multiplier les états.

[Métriques](METRICS.json) · [Code](runner.py). Droits des tiers conservés, comparaison TWIN non appariée, réserve fermée.
