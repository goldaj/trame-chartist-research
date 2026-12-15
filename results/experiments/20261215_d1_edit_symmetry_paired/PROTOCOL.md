# D1 · Motifs d’édition symétrisés, à même âge et mêmes fenêtres

Transfert des [motifs symétrisés GRAM](../20261215_gram_edit_reversal_symmetry/REPORT.md), sans recherche de combinaison ni modification des fenêtres/garde/gel du [pilote D1](../20261215_d1_edit_distance_early_motif/REPORT.md). Convention de plat issue du même TRAIN 2017–19, mêmes origines 2020/2021.

- Contraste terminal : ancien et nouveau couple sur toutes fenêtres admissibles, même régression à une dimension sur logit TWIN avec pénalité 0,03, même repli. Compter la classe A/B/égalité et le nombre de différences de verdict. Aucun choix selon le score.
- Contraste précoce : chaque couple ne peut modifier la prévision que sur les journées **où les deux** ont la première frontière certaine avant le 8e pas, y compris si un verdict est neutre. Refit des deux bras sur cette même sous-population TRAIN ; signal disponible des deux côtés au pas 7, TWIN à l’origine et repli identique partout ailleurs. Ce contrôle isole l’effet du couple plutôt que nombre d’activations ou jour d’arrivée.
- Rapporter fréquences, BA, Brier, corrections et q05, y compris négatifs. Garde UTC avant fit, sources hachées, pas de prix, cas ou réserve. Une comparaison unique en exploration, pas un test de confirmation.
