# VALID — Projection des deux appariements : où se trouve l’information ?

Deux relectures identiques. Identités confirmées sur **65 536 quadruplets**. En dimension un, l’écart direct–croisé vaut deux fois la longueur de recouvrement des deux intervalles, avec un signe déterminé par leurs orientations. La distance Manhattan additionne les écarts sur les axes d’origine ; Chebyshev additionne la moitié des écarts sur les deux diagonales x+y et x−y. Cela explique comment le même appariement peut changer de préférence sans que les données changent.

Parmi les **320 oppositions strictes**, les quatre points sont toujours distincts, et 192 cas font bouger les deux axes dans chacune des paires. Pourtant, au niveau des écarts d’appariement, **un seul axe d’origine contribue dans les 320 cas** ; une seule diagonale contribue dans 256 cas, et les deux dans 64. Les amplitudes des écarts sont toujours **2 en Manhattan et 1 en Chebyshev** sur cette grille. Il est donc inutile d’ajouter ces amplitudes comme nouveaux champs conditionnels à la clôture. L’axe actif ou la structure diagonale restent des champs possibles à masquer séparément.

Reproduction : `node research/trame_parallel/valid_norm_matching_projection.js`. Aucun ajustement, pas de nouveau décompte.
