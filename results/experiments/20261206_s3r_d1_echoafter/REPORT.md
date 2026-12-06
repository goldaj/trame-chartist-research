# D1-78 · ECHOAFTER

**Les répliques de prix font jeu égal avec TWIN.** Pondérer les paires de chocs selon l'écart horaire donne **54,529 % contre 54,521 %**, un écart de **+0,0084 point** (IC mensuel apparié 95 % [−0,268 ; +0,286]). Deux plis annuels seulement progressent face au témoin sans ajout, aucun gain établi contre les autres.

| Variante | Sur les 1 826 origines D1 | Brier |
|---|---:|---:|
| TWIN seul | 54,521 % | 0,247736 |
| TWIN + répliques à décroissance 2h/6h | 54,529 % | 0,247740 |
| TWIN + répliques avec fenêtres franches 4h/8h | 54,478 % | 0,247740 |
| TWIN + répliques après permutation des impulsions | 54,470 % | 0,247741 |

Il y a des paires de chocs rapprochés sur **1 515 jours sur 1 826 (83,0 %)** ; la version pondérée diffère des fenêtres franches sur 1 513 jours. Les trois extensions ont un rang centré effectif de quatre. La fixture montre une réponse à l'espacement des mêmes chocs, mais aucun gain directionnel stable. Il ne s'agit pas d'une estimation de contagion ou de la probabilité d'un choc futur.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_78_ECHOAFTER.md) · [Code](../../../research/s3r_d1/echoafter.py) · [Agrégats](metrics.json). Fixtures espacement, seuil strict, causalité et échelle passées ; TWIN et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.echoafter --out daily78`. Réserves intactes.
