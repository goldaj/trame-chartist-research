# D1-345 · CLOCKCONFIRM : attendre les deux confirmations ne sauve pas la grammaire

Les mêmes budgets de variation et de volume qu’en D1-344 donnent cette fois une fermeture lorsque **les deux** sont atteints, ou au bout de six heures. Le nombre de fragments fermés avec les deux budgets atteints passe de 3 021 à 5 596 sur 1 706 jours ajustables ; la durée passe de **2,75 à 3,85 heures** et 1 299 origines conservent un fragment ouvert. Le témoin à volumes permutés a une durée moyenne de 3,92 heures, proche mais non appariée exactement.

| Bras (1 826 jours) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Premier budget | 53,817 % | 0,248045 |
| Coupe fixe | 52,368 % | 0,248128 |
| Deux budgets, volumes permutés | 52,961 % | 0,248083 |
| Deux budgets, volumes réels | 52,783 % | 0,248208 |

Attendre les deux seuils fait **−1,737 point** face à TWIN (IC mensuel apparié descriptif [−3,260 ; −0,180] points) et **−1,034 point** face à la première arrivée (IC [−2,378 ; +0,339]). Le résultat ne retient aucune variante pour confirmation. La coupe fixe et la course à un seuil se reproduisent exactement ; fixtures de confirmation, expiration et fragment ouvert ; deux exécutions identiques octet pour octet. [Code](../../../research/token_grammar/clockconfirm_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée.