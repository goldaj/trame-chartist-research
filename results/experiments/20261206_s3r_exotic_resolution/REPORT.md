# H1-170 · RESOLUTION

**Sur ces trois variantes H1, la limite immédiate est le peu de décisions modifiées.** Le diagnostic simule un écart détectable avec 80 % de probabilité de +0,05 à +0,14 point sur 60 mois rééchantillonnés. Cette résolution est nettement plus fine que pour les trois variantes D1 testées, en partie parce que les décisions H1 sont moins souvent différentes du témoin.

| Variante | Décisions modifiées sur 43 800 | Écart simulé détectable à 80 % (60 mois, correction à trois) | Écart maximal à décisions modifiées fixées |
|---|---:|---:|---:|
| H1-167 ACCELERANDO | 343 | +0,108 pt | +0,780 pt |
| H1-168 THINWICK | 482 | +0,144 pt | +1,102 pt |
| H1-169 INLAY | 50 | +0,048 pt | +0,113 pt |

La dernière colonne est un diagnostic descriptif supplémentaire : la précision équilibrée ne change que sur les décisions qui diffèrent ; même si toutes ces différences favorisaient le candidat, leur poids total borne le gain sur cette cohorte. Il faut modifier au moins **4,286 points de masse de décisions pondérée par classe** pour passer de CUT (55,714 %) à 60 % ici, et davantage si certaines modifications nuisent. Les perturbations artificielles de la simulation ne sont donc pas toutes réalisables avec le nombre de différences de ces variantes. Cela ne borne pas la performance d'autres grammaires, ni celle d'un autre historique.

Aucun nouvel entraînement, aucune variation de cible ou de seuil, ni réserve ouverte. Échantillonnage indépendant des mois uniquement dans le diagnostic ; la résolution ne constitue pas une garantie prospective. Fixtures d'identité et monotonicité, dates/labels/seuils et replay bit à bit.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_170_RESOLUTION.md) · [Code](../../../research/s3r_exotic/resolution.py) · [Agrégats et empreintes](metrics.json) · [Contrepartie D1](../20261206_s3r_d1_resolution/REPORT.md). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.resolution --out exotic170`. Reconstituer auparavant les archives H1-54, 167, 168 et 169.
