# H+1 : sept indicateurs classiques réunis, +0,090 point sans gain établi

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **38 999 origines TRAIN** avant 2017, **43 800 origines MONITOR** sur le repère CUT. Les comparateurs EMA, SMA, RSI, stochastique et momentum ne lisent que les bougies H4/D1 entièrement closes et utilisent des ratios, pas des niveaux en dollars. Il s’agit d’un parallèle de recherche, pas d’une reproduction des déclenchements du bot.

| Représentation | Précision équilibrée | Corrections / nouvelles erreurs | Brier ↓ |
|---|---:|---:|---:|
| CUT | 55,714 % | — | 0,245642 |
| H4 seul | 55,731 % | 422 / 416 | 0,245525 |
| D1 seul | 55,723 % | 207 / 205 | 0,245590 |
| Panneau H4+D1 | **55,804 %** | **431 / 393** | 0,245528 |
| Signes H4+D1 seuls | 55,762 % | 408 / 388 | 0,245583 |
| Panneau retardé | 55,745 % | 282 / 270 | 0,245562 |

Les **38 corrections nettes** du panneau mettent l’écart à **+0,090 point** contre CUT. Son intervalle par mois est **−0,012 à +0,195 point** ; face au panneau retardé **−0,050 à +0,164**. Le gain de direction n’est pas établi. H4 seul conserve le plus petit Brier du lot. Aucun candidat promu.

Depuis les historiques épinglés, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Vérifications des clôtures, des RSI de contrôle et du préfixe réussies. Pas de prix ni prévisions par cas publiés, réserve fermée, aucun déploiement.