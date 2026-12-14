# VALID · La mémoire du menu CENSOR n’indique pas quand basculer

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| Version, précision équilibrée | 2020 (8 760 h) | 2021 (8 760 h) | Corrections / nouvelles erreurs, 2020 puis 2021 | Borne basse du contraste à CUT, 2020 puis 2021 |
|---|---:|---:|---:|---:|
| CUT | 56.830 % | 53.807 % | 0/0 puis 0/0 | 0.000 puis 0.000 pt |
| Majorité | 54.804 % | 53.093 % | 832/1010 puis 781/844 | -2.784 puis -1.409 pt |
| Mémoire cumulée | 56.729 % | 53.697 % | 45/57 puis 7/17 | -0.250 puis -0.219 pt |
| 720 h | 55.942 % | 53.297 % | 346/423 puis 594/643 | -1.614 puis -1.134 pt |
| 168 h | 56.498 % | 53.407 % | 460/488 puis 650/688 | -0.924 puis -0.974 pt |
| 168 h, retard d’une semaine | 55.702 % | 52.989 % | 432/531 puis 668/743 | -1.750 puis -1.454 pt |
| Oracle avec réponses, non causal | 74.037 % | 70.655 % | 1508/0 puis 1475/0 | 16.654 puis 16.450 pt |

Le menu diverge de CUT sur 3 349 et 3 063 origines. La fenêtre récente fait mieux que son homologue retardée, mais reste sous CUT dans les deux années ; cela ne prouve pas une valeur propre de la récence (le nombre de bascules diffère entre ces bras). La mémoire cumulée change respectivement 102 et 24 décisions, et dégrade plus qu’elle ne corrige. Les experts étaient gelés avant cet essai. Les taux de classes utilisés comme poids sont ajustés avant 2020 ; les performances en ligne ne sont évaluées qu’à partir de 2020. Les cibles déjà arrivées mais de même horodatage que l’origine sont écartées du routeur par garde stricte. L’oracle ne sert qu’à mesurer la marge possible et ne fournit aucun attribut au routeur.

Verdict : aucune promotion. Chercher une variable observable distincte des désaccords, ou un témoin réellement apparié en nombre de bascules, plutôt que réoptimiser la fenêtre sur ces deux années. Réexécution : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py CUT54.npz CENSOR115.npz`. Aucun prix ni prévision unitaire publiée, pas de réserve.
