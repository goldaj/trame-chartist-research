# H1 · Transport du rang ordinal entre deux moitiés de rendements

**Résultat négatif sur les deux fenêtres.** Même mécanisme de rang que GRAM J1, autre horizon et archives horaires. 18 des 20 nouveaux scores/rejeux correspondent exactement aux décisions LAST ; les deux non identiques dégradent ce témoin.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_h1_clock_close_location/REPORT.md). Préenregistrement `d0f383d8ffd0018a469476c1c64310d15f73da7b`, code retrouvé à l'identique avant calcul. 16 SHA, contrôle 6 561 mots synthétiques (4 790 variations interleaved), 364 préfixes, deux exécutions mono-CPU identiques 4,690/4,987 s, SHA-256 sortie locale `d20a93d8411ea881332899b71578319e78f3c2fb6ada86d117624421f6e0ad15`. 4/4 BA témoins parent reproduites exactement (parent local SHA `f37cce8b452a8599b17b26bdbe2d46cf091228b485b3dfda073aaed5ea11f592`). 20 scores nouveaux dont témoins, 24 évaluations/rejeux. TRAIN 4 215, CAL 4 416, deux TEST 1 335.

| Bras | Août–sept BA % | Borne gain LAST pt | Nov–déc BA % | Borne gain LAST pt | Double appui /1335 |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | — | 57,019 | — | — |
| COUNT8 | 55,268 | — | 57,022 | — | — |
| CROSS-SIGNED | 54,115 | -1,895 | 56,371 | -1,683 | 1335/1335 |
| CROSS-ABS | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| CROSS-SIGN | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| CROSS-ROT | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| CROSS-LAG7 | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| PAIRED | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| HALF-NET | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| RANK-LAST | 54,954 | 0,000 | 57,019 | 0,000 | 1332/1329 |
| CROSS-INTERLEAVED | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |
| CROSS-LOC | 54,954 | 0,000 | 57,019 | 0,000 | 1335/1335 |

- CROSS-SIGNED 54,115 puis56,371 % contre LAST54,954 puis57,019. 33R/48D et34R/44D ; toutes réparations de classe1 et tous dommages classe0. Bornes vs LAST −1,895 / −1,683 pt, vs COUNT −2,198 / −1,646 pt. Appuis complets ne suffisent pas pour séparer les deux classes utilement.
- CROSS-LOC, position de clôture plutôt que rendement, donne 809/838 codes distincts du candidat sur 1 335 dates, mais reproduit EXACTEMENT LAST sur les deux fenêtres. ABS/SIGN/ROT/LAG7, PAIRED/HALF-NET/RANK-LAST/INTERLEAVED aussi. Aucun gain positif par blocs pour LAST ou COUNT.
- Maximum plafond double appui55,947 % (ROT août–sept) puis57,404 % (SIGNED nov–déc). En J1 GRAM, inversion était un alias mathématique ; ici les alias sont des identités de décision observées, pas une preuve d'identité universelle. 0/20 BA≥60 %. Les résultats convergent avec WORLD et GRAM J1, qui utilisent d'autres fenêtres et mêmes contrôles de contenu. Clore cette famille sans retune. Réserve fermée ; aucun modèle promu.
