# H1-1273 · Rangs conditionnés aux extrémités

**55,699 %** contre **55,714 %** CUT, écart −0,015 point (IC95 % par mois [−0,120 ; +0,090]). Même score en retirant le rang global ou le rang intérieur dans leurs ablations séparées. Bords seuls 55,701 %, durée seule 55,722 %, histogramme seul 55,720 %. Première fermeture avec quartile global imposé 55,728 % contre 55,720 % pour sa version non imposée ; pas de gain validé, ni de retouche du seuil. Sur masque commun du candidat, bords et durée font mieux que la combinaison complète.

4 656 fermetures sur 43 800 origines (10,63 %), dont 377 / 1 373 / 1 471 / 1 435 par longueur. TRAIN long 3 986. Le contrôle médiane ferme 26 004 fois et score 55,646 %. TRAIN court 55,641 %, étendu 55,330 %. Une règle plus présente n’est pas plus informative ici.

Fixture Python exhaustive passée et deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/conditioned_permutation_rank_h1_1273.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/conditioned_permutation_rank_h1_1273.py). Pas de changement de repère ni accès à la réserve.
