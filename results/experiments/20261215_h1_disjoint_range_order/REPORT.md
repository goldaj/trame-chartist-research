# H+1 : le sens des plages séparées ne bat pas CUT

Deux plages horaires sont disjointes si la plus basse a un maximum strictement inférieur au minimum de l'autre. Leur part sur toutes les paires est de 42,41 % et 45,77 % en moyenne. En retournant les 23 bougies anciennes sans toucher à la dernière, le nombre total de plages disjointes reste invariant ; l'ordre de la signature change sur 8 758 puis 8 759 des 8 759 origines. La fixture inverse le signe sans modifier le contenu ; contrôles de troncature causale passés. Une collision de nom dans la fixture a été corrigée (aucune règle du test modifiée).

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Commun non orienté | 56,600 % | 53,464 % |
| Ordre réel | 56,436 % | 53,458 % |
| Ordre partiellement inversé | 56,255 % | 53,322 % |

L'ordre réel fait mieux que l'inversé en 2021 (+0,136 point, intervalle [+0,012 ; +0,264]), mais ne bat ni CUT ni la base non orientée. Face à CUT : 146/180 puis 136/167 réparations/dégradations. Aucun trajet intrabougie ou accès à la réserve. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`.