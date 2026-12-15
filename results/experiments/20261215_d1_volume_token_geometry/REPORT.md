# D1 : le 60,06 % de 2020 ne survit pas à un recodage des mêmes tokens

Aucun jour ne change de catégorie. Seule change la distance numérique entre catégories que voit la régression, avec même budget de cinq champs et même seuil. Les catégories présentes sur test sont toutes vues en TRAIN. BTC/USD J+1, 365/366/365 jours chronologiques.

| Année | TWIN | Neuf rangs globaux (ordinal et empirique) | Volume signé ordinal | Mêmes tokens, coordonnées empiriques | Décisions modifiées (signé) |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 52,29 % | 51,70 % | 52,00 % | 3 |
| 2020 | 56,65 % | 59,02 % | 60,055 % | 59,02 % | 4 |
| 2021 | 55,70 % | 55,68 % | 55,68 % | 55,42 % | 3 |

Le témoin global ne modifie aucune décision ; ses classes étant quasi équiprobables, les deux géométries sont proches d’une transformation affine, absorbée par le centrage. En 2020 les quatre changements du token signé sont quatre dégradations (−1,03 pt, IC bootstrap apparié par mois [−1,92 ; −0,24] pt). Le Brier s’améliore légèrement (0,242275 → 0,242253), ce qui montre que le diagnostic porte sur les cas proches du seuil, pas sur une disparition de toute information probabiliste. En 2019 et 2021 les IC des différences traversent zéro. Le découpage conserve l’information de signe, mais **le franchissement de 60 % dépend du décodeur sur un seul lot connu**. Pas de promotion, pas d’ouverture de la réserve.

[Protocole](PROTOCOL.md), [code](check.py), [métriques](metrics.json). Exécuter avec les mêmes entrées et dépendances que le replay signé D1 : un fil `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`, depuis le répertoire expérimental qui contient les entrées gelées. Aucun poids, cours ou résultat individuel. Mesure exploratoire, pas de conclusion de rentabilité.
