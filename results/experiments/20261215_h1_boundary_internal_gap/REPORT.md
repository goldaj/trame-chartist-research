# BTC H+1 : séparer les mouvements entre bougies ne bat pas CUT

Sur les 17 520 fenêtres complètes, le saut entre la clôture précédente et l'ouverture suivante représente en médiane **6,99 %** de la variation absolue additionnée des deux canaux. L'identité du chemin de clôture est préservée exactement à la précision numérique par la somme saut + intrabougie. Les sauts ne sont pas un carnet d’ordres ni une preuve de défaut du flux.

| Version | BA sur les mêmes heures | Réparations / dégradations |
|---|---:|---:|
| CUT | 55,308 % | — |
| Canaux au bon instant | 55,222 % | 72 / 87 |
| Sauts décalés de six bougies closes | 55,243 % | 33 / 44 |
| Canaux échangés | 55,057 % | 133 / 176 |

L’alignement réel ne bat ni CUT ni son témoin décalé ; IC apparié mensuel contre CUT [−0,178 ; +0,010] point. Les deux premiers Brier sont légèrement meilleurs que CUT mais cela ne valide aucune bascule de direction. Référence globale CUT 55,714 % sur 43 800 origines, séparée du lot local. Fixtures de séparation des canaux et mutation après cutoff vérifiées, aucune réserve ni sortie individuelle. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
