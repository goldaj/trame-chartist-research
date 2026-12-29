# Déplacement des bornes H+1 — résultat exploratoire

Protocole [gelé](PROTOCOL.md) avant calcul, commit 77d1e9935226d944728a494828120ca43f400965; deux replays identiques, SHA agrégat 55eb406396588a1ff6d9c3ed73fb265c4f01d71d566b467252dcff565c8b8745. 16 SHA archives, 376 contrôles de préfixe, TRAIN 4 323, période 2018 inutilisée 4 416, deux fenêtres DEV de 1 443 origines. 20 évaluations distinctes. BA %, bornes en points, réparations/pertes vs LAST.

| Fenêtre | Bras | BA | Borne vs LAST | vs COUNT | R/P | Masque |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55.099 | 0.000 | -0.630 | 0/0 | — |
| 2019AugSep | COUNT8 | 55.381 | 0.000 | 0.000 | 5/1 | — |
| 2019AugSep | BOUNDARIES | 55.322 | -0.753 | -1.048 | 59/60 | — |
| 2019AugSep | DOMINANCE | 54.374 | -2.161 | -2.387 | 107/126 | — |
| 2019AugSep | RELATION | 55.099 | 0.000 | -0.630 | 0/0 | — |
| 2019AugSep | AGREE | 54.374 | -2.161 | -2.387 | 107/126 | — |
| 2019AugSep | GAPREL | 55.691 | -1.510 | -1.745 | 238/227 | — |
| 2019AugSep | BOUNDARY-LAG | 54.898 | -0.399 | -0.875 | 0/3 | — |
| 2019AugSep | DISAGREE-ROUTER | 55.171 | -0.140 | -0.492 | 2/1 | 475/1443 |
| 2019AugSep | CONTAIN-ROUTER | 55.099 | -0.146 | -0.511 | 1/1 | 461/1443 |
| 2019NovDec | LAST | 56.902 | 0.000 | -0.071 | 0/0 | — |
| 2019NovDec | COUNT8 | 56.764 | -0.349 | 0.000 | 1/3 | — |
| 2019NovDec | BOUNDARIES | 56.793 | -1.225 | -1.077 | 65/68 | — |
| 2019NovDec | DOMINANCE | 56.609 | -1.747 | -1.595 | 114/121 | — |
| 2019NovDec | RELATION | 56.902 | 0.000 | -0.071 | 0/0 | — |
| 2019NovDec | AGREE | 56.609 | -1.747 | -1.595 | 114/121 | — |
| 2019NovDec | GAPREL | 54.026 | -5.062 | -4.919 | 219/260 | — |
| 2019NovDec | BOUNDARY-LAG | 56.973 | 0.000 | -0.005 | 1/0 | — |
| 2019NovDec | DISAGREE-ROUTER | 56.902 | 0.000 | -0.071 | 0/0 | 474/1443 |
| 2019NovDec | CONTAIN-ROUTER | 56.694 | -0.417 | -0.212 | 0/3 | 458/1443 |

## Conclusions

- La relation de containment/disjonction avec le signe reproduit LAST exactement sur les deux fenêtres (0 changements). Le codage accord/désaccord avec le milieu, à signe fixé, est une relabellisation bijective du signe du déplacement du milieu : résultats DOMINANCE et AGREE identiques, pas deux mécanismes indépendants.
- GAPREL est le plus haut point en août/septembre (55,691 % vs 55,099 ; 238 réparations, 227 pertes, borne −1,510) mais retombe à 54,026 % vs 56,902 (219 réparations, 260 pertes). Non transportable sur le lot.
- Des masques couvrant ~32–33 % des dates ne suffisent pas : COUNT8 est extrêmement proche de LAST. Route désaccord n'effectue que trois changements en août/septembre et zéro en novembre/décembre. Containment effectue deux puis trois changements, sans gain robuste.
- Aucun bras n'a une borne strictement positive vs les deux témoins. Ne pas modifier le modèle ni retuner les catégories sur ces fenêtres. CUT55,308 % est une référence historique non appariée, pas une comparaison. Réserve fermée ; aucun gain financier déduit.
