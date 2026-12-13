# VALID · Le témoin uniforme confirme l’absence de gain des boucles J+1

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Le décodage des rangs vérifie la bijection sur **1 578 classes synthétiques**, puis sur toutes les journées chaque somme des sous-comptes égale le nombre d'ordres restants. Un seul rang pris avec la graine gelée, sans refaire les tirages identiques. Extrémités, comptes d’arcs, préfixes immuables, empreintes et minuit UTC vérifiés.

| Bras sur 1 826 jours | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Boucles dans l’ordre réel | 52,307 % | 0,248202 | 93 / 139 |
| Boucles, ordre compatible tiré uniformément | 52,265 % | 0,248165 | 100 / 146 |

Le témoin change **1 688 mots** et **1 007 signatures** ; le [mélange antérieur](../20261213_d1_loop_euler_witness/REPORT.md) en changeait 1 687 et 1 004. L'ordre réel dépasse le témoin uniforme de **0,042 point**, IC apparié [−0,893 ; +0,984]. Le signe de l'écart diffère de l'ancien tirage, mais la conclusion est la même : la grammaire reste sous TWIN et n’a pas montré d’apport d’ordre au-delà des transitions. Ce n'est pas une nouvelle cohorte indépendante ni un test exhaustif des scores sur tous les ordres. Aucun cas ni prix publié et réserve fermée.
