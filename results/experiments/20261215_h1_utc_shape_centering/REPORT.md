# H+1 : la surprise relative à l’heure UTC ne fait pas mieux que CUT

Pour cinq statistiques de forme, retirer la moyenne de chacune à l’heure UTC d'origine, calculée uniquement sur TRAIN. Le témoin utilise la moyenne d'une heure décalée de trois heures. Toutes les cellules centrées ont une moyenne TRAIN nulle, et la reconstruction des formes brutes par indicatrices est exacte à la précision flottante. Contrôle de troncature réussi.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Forme brute | 56,761 % | 53,512 % |
| Centrage horaire | 56,772 % | 53,524 % |
| Centrage décalé | 56,761 % | 53,524 % |
| Forme brute + indicatrices | 56,570 % | 53,412 % |
| Centrage horaire + indicatrices | 56,558 % | 53,412 % |

Le centrage change la BA face au brut de +0,011/+0,012 point, intervalles [−0,022 ; +0,054] et [−0,045 ; +0,070]. Les deux variantes avec indicatrices ont le même espace linéaire et des écarts de décision de seulement 3/0 sur 8 759 origines ; seules les coordonnées et leur régularisation diffèrent. On ne compte pas les gains de cette variante comme preuve d'un nouveau langage. Brier des indicatrices légèrement inférieur à CUT mais direction moins fiable. Aucun gain prévisible reconnu, réserve fermée. [Protocole](PROTOCOL.md), [métriques](metrics.json), rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`.