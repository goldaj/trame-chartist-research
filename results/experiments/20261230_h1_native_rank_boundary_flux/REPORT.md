# Transport natif H1 du flux de rang frontal

**Verdict : non promu.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/tree/506c9823218a06d7d136069d3dbe68771fd267fc/results/experiments/20261230_h1_native_rank_boundary_flux). 16 nouvelles évaluations, 4/4 BA témoins parent reproduites. La représentation modifie effectivement certains codes, mais pas les décisions de six grammaires sur huit, et les deux autres ne se transportent pas. Cohortes 4215 TRAIN, 4416 CAL, 1335 TEST dans chacune des deux fenêtres 2019, mêmes origines.

| Fenêtre | Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Dual | R/D vs LAST | Plafond dual % |
|---|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — | — |
| 2019AugSep | ABS-FLUX | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 54,954 |
| 2019AugSep | SIGNED-FLUX | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 55,193 |
| 2019AugSep | ABS-PAIR | 54,627 | -1,175 | -1,554 | 1335 | 24/26 | 55,229 |
| 2019AugSep | SIGNED-PAIR | 54,689 | -0,715 | -1,059 | 1332 | 3/7 | 55,098 |
| 2019AugSep | JOINT | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 55,738 |
| 2019AugSep | ROT-FLUX | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 55,452 |
| 2019AugSep | LAG7-FLUX | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 55,415 |
| 2019AugSep | REV-FLUX | 54,954 | 0,000 | -0,632 | 1335 | 0/0 | 54,954 |
| 2019NovDec | LAST | 57,019 | — | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — | — |
| 2019NovDec | ABS-FLUX | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,329 |
| 2019NovDec | SIGNED-FLUX | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,412 |
| 2019NovDec | ABS-PAIR | 56,950 | -1,018 | -1,070 | 1335 | 27/27 | 57,685 |
| 2019NovDec | SIGNED-PAIR | 57,111 | -0,364 | -0,370 | 1331 | 7/6 | 57,182 |
| 2019NovDec | JOINT | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,220 |
| 2019NovDec | ROT-FLUX | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,019 |
| 2019NovDec | LAG7-FLUX | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,019 |
| 2019NovDec | REV-FLUX | 57,019 | 0,000 | -0,157 | 1335 | 0/0 | 57,329 |

Flux ABS/SIGNED différents sur 940/1335 puis 932/1335 origines ; aucun changement de décision par ces seuls flux, malgré soutien intégral. Cases du flux absolu : 285/243/300/221/286 puis 298/249/270/209/309. REV-FLUX exact relabel, 0 écart de décision sur les deux fenêtres. ABS-PAIR modifie 50 puis54 décisions : 24R/26D puis27R/27D, les réparations toutes en classe0 et les dommages en classe1. SIGNED-PAIR modifie 10 puis13 décisions, 3R/7D et7R/6D, réparations en classe1 et dommages en classe0. Même ce dernier gain nominal en nov–déc (57,111 vs57,019 %) a une borne négative −0,364 pp contre LAST et −0,370 contre COUNT8. JOINT relève le plafond à 55,738 % au premier lot sans basculer le moindre cas. Maximum dual ABS-PAIR 57,685 % au second lot ; pas de plafond soutenu à 60 %.

12/16 alias LAST, 0/16 bornes positives LAST ou COUNT8, 0/16 BA ≥60 %. CUT H1 55,308 % et TWIN J1 56,317 % descriptifs, non appariés faute de vecteurs exacts. Laisser cette famille non promue sans retuning.

## Reproduction

16 SHA des fichiers OHLC natifs antérieurs à 2022, ordre UTC, cohérence OHLC et amorçage des segments ; 19 683 fixtures ternaires, flux non nul 8 748, ABS/SIGNED différents 10 626, symétries et conservation de concordance signée exactes. 364 préfixes recalculés. Deux exécutions indépendantes identiques bit à bit, 4,759 s et 4,405 s, SHA-256 sortie locale `94efad0f4701a1b89f4ec5407f9cb831b6254080488d05ed6555439e594f16c2`. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC2018H1 BTC2018Q3 BTC2018Q4 BTC2019_4mois`. Un CPU et 1000 blocs bootstrap circulaires 24 heures par fenêtre. Pas de prix ni prévision individuelle publiée, réserve 2022–26 fermée, aucun ordre, compte ou résultat financier.
