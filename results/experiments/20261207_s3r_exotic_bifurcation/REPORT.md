# H1-202 BIFURCATION : les rapports entre branches ne battent pas CUT

**55,622 %** contre **55,714 %** (−0,092 point ; intervalle apparié [−0,173 ; −0,011] point). Sans signe 55,697 % ; avec heures réordonnées 55,652 %. Brier du candidat et de CUT pratiquement identique (0,245642 arrondi pour chacun). Aucun avantage de la dominance orientée dans les arbres de 2, 4 et 8 heures testés.

43 800 origines, dont 42 384 ajustables. 388 décisions changent, au plus 0,89 point pondéré sur ce même ensemble de décisions ; seuls 20 des 58 mois ajustables battent CUT. Un arbre régulièrement découpé ne teste pas toutes les segmentations adaptatives.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_202_BIFURCATION.md) · [Code](../../../research/s3r_exotic/bifurcation.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.bifurcation --out exotic202`. Réserves 2022–26 intactes.