# H1-1149 — Excursions à trigrammes conservés

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve 1 016 clôtures. Sur BTC, **17 clôtures sur 43 800** (0,039 %), dont 16 fenêtres disjointes, 6 moments négatifs et 11 positifs. Le TRAIN principal ne fournit que 28 motifs et le TRAIN court 15 : **pas d’ajustement** de ces bras de frontière. Le score de 55,714 % est simplement celui de CUT dans ces cas, pas un score du nouveau découpage.

Avec 2012, TRAIN fournit 60 motifs et permet l’ajustement. Le port donne **55,373 %**, identique en précision équilibrée aux témoins durée, histogramme, champ masqué, éligibilité et retard du même TRAIN. Le résultat ne distingue pas la permutation sur cette cohorte, et perd 0,341 point face à CUT. Le témoin mèche entraîné sur 2013–16 donne 55,734 % nominal, identique à son histogramme. La rareté réelle est nettement plus forte que sur la fixture uniforme.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/trigram_loop_swap_h1_1149.py sortie`. Réserve fermée.
