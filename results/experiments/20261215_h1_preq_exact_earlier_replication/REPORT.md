# H1 : le gain sur le token exact se réplique sur 2018–2019

[Protocole gelé](PROTOCOL.md) · [code](check.py) · [métriques](metrics.json). Référence d’implémentation : [test préquentiel directionnel](../20261215_preq_next_token_multi_strategy/REPORT.md) et [version token exact](../20261215_preq_multinomial_exact_token/REPORT.md). Les deux scripts exigés en entrée par `check.py` sont les `check.py` de ces expériences, dans cet ordre. Le lancer depuis la racine des entrées gelées. Aucun prix ni prévision unitaire n’est publié.

| Initialisation → test | Grammaire | Top-1 figé | Top-1 après chaque clôture, pas décroissant | Diff., IC 95 % apparié par mois |
|---|---|---:|---:|---:|
| 2017 → 2018–19 | Mouvement (critère principal) | 38,62 % | 41,71 % | +3,08 points [2,11 ; 4,06] |
| 2017 → 2018–19 | Récurrence | 38,57 % | 41,56 % | +3,00 points [2,11 ; 3,95] |
| 2019 → 2020–21 | Mouvement | 34,22 % | 35,05 % | +0,83 point [0,03 ; 1,68] |
| 2019 → 2020–21 | Récurrence | 34,05 % | 34,86 % | +0,81 point [0,03 ; 1,71] |

Cohortes de test de 17 520 h, 8 758 et 8 759 exemples d’initialisation. Le gain principal est positif les deux années de la cohorte ancienne (+3,21 et +2,96 points), contrairement à la récente (−0,25 puis +1,91). Les probabilités s’améliorent en moyenne sur les deux fenêtres (log-loss mouvement 1,25784 → 1,22330 et 1,32019 → 1,31303). La cohorte récente refait une fenêtre déjà explorée et n’est pas une validation indépendante supplémentaire. L’alphabet a la même sémantique sur les deux cohortes, mais le seuil d’amplitude est déterminé sur leur TRAIN respectif ; comparer les écarts internes plutôt que les niveaux absolus entre périodes. Le score de direction du mouvement mis à jour reste sous le CUT gelé : **55,37 % contre 57,27 %** sur la période ancienne, **53,15 % contre 55,31 %** sur la récente. Cela confirme une utilité pour le **token exact**, pas un avantage directionnel sur CUT ni l’objectif 60 %. Réserve 2022–2026 fermée.
