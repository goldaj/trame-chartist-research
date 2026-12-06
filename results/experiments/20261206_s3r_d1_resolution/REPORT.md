# D1-94 · RESOLUTION

**Dans cette simulation, les 60 mois D1 distinguent mal un gain de +1 point.** En rééchantillonnant les désaccords observés entre TWIN et les trois derniers candidats, un gain injecté de +1 point est détecté dans **14 à 26 %** des répétitions après correction pour trois tests. À 60 mois, il faut environ **+2,0 à +2,8 points** pour atteindre 80 % de détection dans ces configurations.

| Écart simulé détecté avec 80 % de probabilité | 24 mois | 60 mois | 120 mois | 240 mois |
|---|---:|---:|---:|---:|
| D1-91 BIFURCATE (309 décisions différentes) | +4,44 pt | +2,84 pt | +1,99 pt | +1,42 pt |
| D1-92 RANKHARP (150) | +3,06 pt | +1,97 pt | +1,38 pt | +0,98 pt |
| D1-93 JIGSAW (159) | +3,32 pt | +2,12 pt | +1,50 pt | +1,06 pt |

Les durées sont des **tailles de resampling**, pas des historiques supplémentaires ni des estimations prospectives. Les mois sont tirés indépendamment dans ce diagnostic. Les écarts ajoutés à un bruit centré sont fictifs, et non une autre stratégie évaluée. La règle des quatre années gagnantes n'est pas appliquée au calcul de puissance, qui est donc plus permissif que le filtre complet pour ces mêmes scénarios. Ce n'est pas un plafond de performance, ni une raison d'ouvrir la réserve ou de multiplier des fenêtres presque identiques. Aucun entraînement, aucune décision au marché et aucun progrès vers 70 % revendiqué.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_94_RESOLUTION.md) · [Code](../../../research/s3r_d1/resolution.py) · [Agrégats et empreintes](metrics.json). Fixtures d'identité et monotonicité, dates/labels/seuils et agrégat reproduits bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.resolution --out daily94`. Reconstituer auparavant les archives D1-38, 91, 92 et 93.
