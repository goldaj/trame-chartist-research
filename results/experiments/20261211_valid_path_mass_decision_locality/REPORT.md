# VALID — Quel choix change le meilleur chemin ?

Deux relectures des sorties gelées, au seuil de décision propre à chaque origine. **À H+1, aucune des 43 800 décisions** ne change en masquant le meilleur chemin tout en gardant la somme des chemins. Les probabilités changent quand même (écart maximal 0,00261 point de probabilité aux clôtures), insuffisamment pour franchir le seuil. À J+1, seules trois décisions changent : deux réparations aux clôtures et une nouvelle erreur hors clôture. Masquer plutôt la somme change sept décisions horaires (quatre améliorations, trois erreurs nouvelles) et une quotidienne (une amélioration).

Le candidat global agit aussi hors clôture : contre CUT, 85 réparations et 101 nouvelles erreurs sur les fenêtres horaires sans motif ; contre TWIN, 29 réparations et 34 nouvelles erreurs sur les fenêtres quotidiennes sans motif. Le routeur local évite mécaniquement cet effet hors clôture, mais n’améliore pas les références aux deux horizons. L’égalité arrondie du score horaire contre la somme seule cache ici pratiquement aucune différence de décision.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_path_mass_decision_locality.py a` puis `b`, avec les sorties privées des deux pilotes. Aucun réajustement ni accès à la réserve.
