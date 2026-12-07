# H1-204 CAMSHAFT : le nombre de transactions comme horloge ne bat pas CUT

**55,676 %** contre **55,714 %** (−0,039 point ; intervalle apparié [−0,086 ; +0,007] point). Les deux témoins sont quasiment identiques au candidat : 55,673 % en temps fixe et 55,672 % en volume. Le Brier est presque inchangé (0,245639 contre 0,245642). Aucune supériorité attribuable au nombre d'exécutions.

43 800 origines, 36 729 fenêtres éligibles, 35 757 ajustables. 97 décisions changent (0,22 % pondérés), seulement 15 des 51 mois ajustables dépassent CUT. Le nombre d'exécutions par bougie n'offre pas l'ordre des transactions et ne remplace pas un découpage natif transaction par transaction.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_204_CAMSHAFT.md) · [Code](../../../research/s3r_exotic/camshaft.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.camshaft --private crossvenue02 --out exotic204`. Réserves 2022–26 intactes.