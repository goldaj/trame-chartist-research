# D1-125 WATERSHED : la topographie de la courbe ne bat pas TWIN

**54,11 %** contre **54,52 %** pour TWIN (−0,42 point ; IC apparié [−0,99 ; +0,17] point). Le témoin à un pas donne 54,48 % et celui sur les niveaux réordonnés 54,38 %. Le Brier varie très peu : 0,247714 contre 0,247736 pour TWIN. La géométrie des bassins n'améliore pas la direction dans ce test.

1 826 clôtures cibles 2017–21 ; 1 706 ajustables, 56 mois utilisables. Le candidat ne bat TWIN que 6 mois ; 24 décisions sont modifiées (masse pondérée 1,33 %). Le calcul dépend des heures et du voisinage choisis ; il ne décrit ni le carnet d'ordres ni la cause des variations.

[Protocole avant score](../../../research/s3r_d1/PROTOCOL_125_WATERSHED.md) · [Code](../../../research/s3r_d1/watershed.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.watershed --out daily125`. Réserves 2022–26 intactes.