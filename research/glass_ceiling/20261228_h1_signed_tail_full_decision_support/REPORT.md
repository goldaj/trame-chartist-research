# Support nominal des décisions figées — queues signées H+1

**Verdict : identité sur l'alphabet nominal complet, pas seulement sur DEV.** 8742 origines TRAIN 2018, 12 SHA vérifiés, 4096 fixtures. [Protocole](PROTOCOL.md) gelé dans `99db6b498be9976f2afa390e5b5d2518e5f4dc5c`, [code](run.py), [agrégats](metrics.json). Réajustement identique au lot parent, aucune donnée 2019 lue. Pour chaque décodeur, comparer seuil fixe et direction LAST pour tous les symboles possibles du domaine nominal.

| Bras | Cellules nominales | Vues TRAIN | Alias LAST | Marge minimale alignée au seuil (pp prob.) |
|---|---:|---:|---:|---:|
| LAST | 2 | 2 | 2 | 6.172 |
| BAG | 6 | 6 | 6 | 4.341 |
| TAIL-LOW | 6 | 6 | 6 | 4.067 |
| TAIL-REST | 6 | 6 | 6 | 5.132 |
| JOINT | 18 | 18 | 18 | 2.437 |
| ROT | 18 | 18 | 18 | 2.650 |
| REVERSE | 18 | 18 | 18 | 2.763 |
| LAG | 18 | 18 | 18 | 3.014 |

**92/92 cellules nominales identiques à LAST, toutes vues en TRAIN**, 90/90 pour les sept bras enrichis. Aucune cellule inconnue. La marge minimale est strictement positive (JOINT 2,437 points de probabilité). Donc pour cet ajustement figé et seuil .5, aucune autre date, même non vue, ne peut produire une décision différente sur ces alphabets. Pas besoin de rejouer ces mêmes modèles figés ailleurs pour déterminer leur sens. Les probabilités peuvent différer ; refit, autre seuil ou autre encodeur peuvent changer la décision. Ce n'est pas une borne théorique de prédictibilité ni un résultat indépendant sur marché. Aucun prix, compte par cellule, paramètre ni prévision publiée ; aucun nouveau backtest, réserve fermée.
