# H1-1278 · Alignements optimaux d’avances opposées

**55,722 %** contre **55,714 %** CUT, écart +0,008 point (IC95 % par mois [−0,081 ; +0,103]), durée seule au même score. Gain sur la diagonale sans ambiguïté 55,667 %, ambiguïté sans gain obligatoire 55,743 % (exploratoire, aucune confirmation), histogramme 55,720 %, pénalité doublée 55,720 %. Sur masque fermé, candidat 55,717 % et durée 55,717 % à cette précision. Les chemins concurrents existent, mais le mécanisme ne démontre aucun gain.

826 fermetures (1,89 % des 43 800 origines), 205 à 6 et 621 à 8 ; TRAIN long 661. Court 55,615 %, étendu 55,330 %. Une moyenne hypothétique d’avance n’est pas introduite comme chemin réel.

Fixture Python exhaustive et contrôle des suffixes, deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/warp_displacement_tie_h1_1278.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/warp_displacement_tie_h1_1278.py). Pas de changement de repère ni accès à la réserve.
