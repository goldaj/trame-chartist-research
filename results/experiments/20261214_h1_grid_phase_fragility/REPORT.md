# H+1 — la fragilité à la grille ne cible pas les erreurs

Sur **8 757 heures appariées en 2021**, changer légèrement l’origine de la grille de 25 pb inverse le signe du dernier mouvement quantifié dans **3 218 heures (36,75 %)**. Ce groupe contient **1 466 erreurs CUT sur 4 043**. Le témoin à même nombre d’heures, apparié par mois, heure UTC et bande d’amplitude, en trouve médianement **1 486**, entre **1 454 et 1 528** aux quantiles 2,5–97,5 % (64 permutations). Aucun enrichissement d’erreurs établi.

| Règle | Précision équilibrée locale | Globale avec repli |
|---|---:|---:|
| CUT | 53,814 % | 55,714 % |
| Inverse CUT si phase fragile | 50,559 % | 55,065 % |
| Correction idéale dans le groupe fragile | — | 59,065 % |

Le vote inversé cause **1 752 nouvelles erreurs** pour 1 466 réparations (delta local −3,256 points, IC95 % par jours [−4,458 ; −2,089]). Même une correction parfaite sur ce masque ne franchirait pas les 60 % globaux. Le placebo est un contrôle de composition, pas une règle d’exploitation. Aucune autre taille de grille essayée après le résultat.

Fixtures plat/monotone/désaccord exécutées, embargo horaire exact entre dernière minute disponible et origine ; les 12 observations sont des clôtures M5. Source M1 et référence épinglées au [code](grid_phase_fragility.py). Pas de réserve ouverte, ni prix ou prédiction individuelle publiés.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python grid_phase_fragility.py input/BTCUSD_bitstamp_1min_2021.csv.gz exotic54/private_predictions.npz`.
