# WORLD · Le modèle classe mieux les annonces IPC que les publications M2

On juge la probabilité d’une **nouvelle édition**, pas le chiffre publié. La « précision moyenne » mesure le rang des annonces parmi les alertes, sans séparer artificiellement les ex æquo.

| Série | Horizon | Prévalence | Calendrier | Calendrier + contexte |
|---|---|---:|---:|---:|
| M2 | H+1 | 0,136 % | 0,166 % | 0,118 % |
| IPC | H+1 | 0,121 % | 3,175 % | 3,805 % |
| M2 | J+1 | 3,285 % | 2,855 % | 2,982 % |
| IPC | J+1 | 2,920 % | 10,549 % | 21,635 % |

Parmi les huit premières alertes IPC à J+1, le modèle contextuel place **1 à 4** des huit annonces selon le départage des ex æquo. Aucune des neuf publications M2 n’apparaît parmi ses neuf premières alertes à l’un ou l’autre horizon. Le contexte aide le rang de l’IPC, mais à l’heure son Brier est plus mauvais que celui du calendrier seul. L’échantillon ne contient que huit et neuf annonces ; garder un calendrier de publications admissible et comparer à la seule heure prévue, sans sélectionner un seuil sur ces résultats. Aucun chiffre d’inflation ou de M2 prédit ici, ni direction BTC.

Deux relectures identiques. Réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_macro_rank.py <archive_h1> <archive_d1>`.
