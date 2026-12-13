# J+1 · Les chocs contigus changent le certificat, sans battre TWIN

[Protocole avant ajustement](https://github.com/goldaj/trame-chartist-research/commit/a19b573dc15844147ff6c101806321cea465d107) · [Code](check.py). 1 826 jours MONITOR 2017–2021, TRAIN chronologique avec embargo, même TWIN, même Ridge et deux colonnes nouvelles dans chacun des trois bras. Le test horodatage UTC sur trois dates et les deux fixtures passent ; deux sorties identiques.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | **54,521 %** | 0,247736 | — |
| Certificat de bloc contigu | 54,046 % | 0,247791 | 68 / 77 |
| Même contenu, ordre redistribué | 53,198 % | 0,247822 | 53 / 77 |
| Retrait de trois heures arbitraires | 53,122 % | 0,247533 | 115 / 139 |

Le certificat est non neutre sur **816 jours** contre **823** pour le témoin permuté, mais diffère sur **263 jours** ; le retrait arbitraire laisse 377 certificats. La proximité des effectifs agrégés ne signifie donc pas mêmes origines. La forme contiguë gagne +0,847 point face au témoin à histogramme identique (IC mensuel apparié [−0,276 ; +1,980]), mais perd −0,475 face à TWIN ([−1,787 ; +0,861]). Le Brier légèrement meilleur du bras arbitraire n’est pas un gain de direction. Ne pas promouvoir ni balayer d’autres longueurs sur ces mêmes données. Pas de nouvelle validation indépendante, pas de réserve ni sorties par origine publiées.

Rejeu depuis une copie munie des données gelées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`.
