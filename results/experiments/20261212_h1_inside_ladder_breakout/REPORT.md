# H+1 : franchir le dernier intervalle ou son ancêtre ne change pas le verdict

35 040 cibles de la cohorte CUT, 2018–21 : une échelle dans 6 552 cas (18,70 %) : profondeur 1 = 5 923, 2 = 588, 3 = 41. Aucun trou d'entrée sur le lot. Une garde de diffusion positive ferme le paquet une heure avant l'origine, également pour les témoins. Le témoin à deux bougies distingue le candidat seulement 117 fois sur les 6 552 cas, alors que le témoin local en distingue 3 221.

| Variante | BA | Corrections / dégradations |
|---|---:|---:|
| CUT | 56,282 % | — |
| Franchissement d'ancêtre | 56,270 % | 63/67 |
| Franchissement local | 56,270 % | 76/80 |
| Franchissement roulant deux bougies | 56,247 % | 61/73 |

Candidat : −0,012 point, IC mensuel 95 % [−0,085 ; +0,062]. Même en ne prenant a posteriori que ses réparations, le plafond est 56,462 % (ce n'est pas une prévision). Le cas synthétique distingue des clôtures identiques via l'ancêtre ; les 25 perturbations de la clôture à l'origine sont sans effet. Brier brut 0,244859 vs 0,244899, la direction n'augmente pas. Ne pas retenir comme signal. Réserve fermée.

Rejouer depuis le bac, avec [la garde commune](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py) renommée `clock_guard.py` et [le module de métriques](../20261212_d1_signed_order_inversion/order_helper.py) sur PYTHONPATH. Commande `OPENBLAS_NUM_THREADS=1 python /chemin/check.py`.


Périmètre calendaire : la cohorte CUT 2020 [exclut 24 heures par sa garde](../20261212_valid_cut_utc_cohort_reconciliation/REPORT.md), sans incidence sur l'appariement ou les scores de ce rapport.
