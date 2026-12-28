# H+1 — horloge de dominance robuste aux ex æquo

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/a9a3d30dce580200a840287261581b5d5b06d678). Même règle qu'à J+1, arithmétique relative rationnelle. 16 807 fixtures, 1 542 trajectoires ROBUST≠COARSE, 328 préfixes à B=T=0, rangs moyens et causalité contrôlés. 16 SHA, 8725 TRAIN 2018, deux DEV de 1429 origines. Deux exécutions identiques SHA256 ed62f799f75291a82a1fe2fad50ec17de9dd0cf9b2df88354b358f8db026a663. Total de fermetures (y compris les caps) ROBUST/COARSE/EXACT/SIGN/CLOCK-LAG/FIX4 : 1466/1601/1669/1949/1465/2907. Le contrôle décalé contient exactement les fermetures ROBUST retardées présentes dans chaque segment contigu.

| Bras | Août-sept. BA % | R/H vs LAST | Borne Δ pp | Nov.-déc. BA % | R/H vs LAST | Borne Δ pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| AGE | 55.091 | 0/0 | 0.000 | 56.691 | 2/5 | -0.506 |
| ROBUST | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| COARSE | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| EXACT | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| SIGN | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| CLOCK-LAG | 54.715 | 5/11 | -0.736 | 56.426 | 5/12 | -0.976 |
| FIX4 | 55.091 | 0/0 | 0.000 | 56.902 | 0/0 | 0.000 |
| TOKEN-LAG | 54.884 | 11/13 | -0.568 | 56.331 | 2/10 | -1.142 |

**ROBUST, COARSE, EXACT, SIGN et FIX4 reproduisent exactement LAST dans les deux DEV**, soit 55,091/56,902 %. Les codes ROBUST/COARSE diffèrent sur 589/663 origines, ROBUST/EXACT sur 572/604, ROBUST/FIX4 sur 989/1034. La différence de découpage ne devient pas une différence de prévision. AGE modifie 7 décisions seconde fenêtre, pertes ; témoins lag défavorables (CLOCK-LAG 54,715/56,426 % et TOKEN-LAG 54,884/56,331). Le fait que ROBUST batte une mauvaise version décalée ne démontre aucun apport à LAST. Aucun score de60 ni promotion, ni réserve. 18 évaluations. Reproduction `python run.py <2018H1> <2018Q3> <2018Q4> <2019>` avec SHA natifs ; seuls agrégats publiés.
