# BTC H+1 — les enveloppes du chemin ne gagnent pas sur 2019

[Protocole](PROTOCOL.md) fixé avant calcul au commit `d301111a97f241c5b562650e560502dafc92ac67`. Ajustement sur 17 517 origines 2017–18, score seulement sur les 8 760 origines 2019. Labels contrôlés aux clôtures. Aucun calcul de score 2020/21, réserve 2022–26 fermée.

| Bras | Balanced accuracy | Corrections / erreurs introduites | Borne inf. 95 %, points vs CUT |
|---|---:|---:|---:|
| CUT | 57,282 % | — | — |
| Socle seul | 56,978 % | 323 / 335 | −0,715 |
| Enveloppes du chemin réel | 56,854 % | 433 / 458 | −0,917 |
| Enveloppes après permutation des incréments | 56,872 % | 299 / 322 | −0,816 |

L'ordre réel n'apporte rien à cette représentation : **−0,018 point vs permutation, −0,124 vs socle et −0,428 vs CUT**. Aucun gain confirmé, aucune promotion. On ne conclut pas sur d'autres enveloppes ni d'autres modèles. Comme le correcteur réutilise la trace CUT déjà produite, ce n'est pas une nouvelle validation indépendante de CUT.

[Code](run.py) et [métriques](metrics.json), deux exécutions identiques octet pour octet. Exécution : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine-des-entrées> <trace-CUT-npz>`. SHA-256 du code : `5366502234dd9428013ed01ca400330e1719c1c397158080ac239c20936ad65f`, métriques : `2d2b1f82db98178a329827da4feeb923c9054ab1b174bf3720ae82f806711232`. Pas de données individuelles republiées.
