# BTC J+1 : préserver le signe améliore les scores bruts, pas encore la preuve

Deux seules colonnes changent : le rendement du jour et le ratio des volumes. Le zéro garde son symbole ; deux ou quatre cases par signe encodent la magnitude en fonction du TRAIN. Comparaison à cinq ou neuf cases globales au même budget.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Amplitude normalisée | 59,752 % | 54,320 % |
| 5 cases globales | 57,343 % | 55,684 % |
| 5 symboles signés | **59,989 %** | **56,500 %** |
| 9 cases globales | 59,022 % | 55,684 % |
| 9 symboles signés | 59,732 % | **56,513 %** |

Le bras à cinq symboles est **sous 60 % avant arrondi**. Il modifie 23 et 19 prédictions face aux cinq cases globales ; il améliore ces deux scores ponctuels, mais son IC apparié contre le rang global en 2021 est [−1,017 ; +2,772] points et contre TWIN [−1,357 ; +2,844]. Le bras neuf n'a pas non plus de gain confirmé en 2021. Par contre, leurs Brier baissent par rapport aux tableaux globaux et à TWIN les deux années.

Dans les cinq cases globales, respectivement 72/56 dates en 2020 et 53/81 en 2021 ont un signe mélangé dans leur case (retour/volume, comptés séparément). Le codage signé élimine ces ambiguïtés par construction. À garder comme candidat pour une réplication exploratoire préspécifiée, pas comme changement de référence. UTC et comparateurs reproduits ; aucune réserve ni sortie par date. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
