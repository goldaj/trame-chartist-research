# H1-1055 · Jonction de Pareto

Sur 43 800 origines, la jonction stricte de deux axes corps–volume ferme 9 333 fenêtres et obtient **55,619 % contre 55,714 % CUT et 55,621 % à couverture identique.** La jonction ordinaire ferme 12 806 fenêtres et obtient 55,619 % également à l’arrondi. Le delta apparié par mois contre CUT est −0,095 point, intervalle bilatéral 95 % [−0,176 ; −0,010] point. Avec historique TRAIN 2015–16, le bras strict reste sous CUT (55,704 %). Pas de progrès établi vers 60 %.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/pareto_h1_1055.py) · [Métriques](metrics.json). Deux exécutions identiques sur les scores et sur les sorties par cas (gardées privées). Code exécuté avec `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/pareto_h1_1055.py experiments-local/pareto_h1_1055/a`. Les tertiles viennent des 24 heures antérieures au mot, jamais de son futur. Réserve fermée ; aucun test confirmatoire.
