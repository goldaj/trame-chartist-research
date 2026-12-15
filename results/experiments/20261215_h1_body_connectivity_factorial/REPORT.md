# H+1 · La mémoire change réellement les frontières, même en fixant l’écart

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Plan contact × mémoire des corps M5 sur 8 760 / 8 759 origines horaires 2020/21. L’effet s’inverse par rapport à la [grille synthétique entière](../20261215_gram_graph_gap_factorial/REPORT.md) : à vide strict fixé, passer de deux corps à toutes les composantes déplace **3 001 / 2 965** fronts ; changer la convention de contact à mémoire fixée n’en déplace que **538 à 948** selon bras et année. Les contacts exacts de la petite grille synthétique n’indiquaient donc pas la taille du phénomène réel.

| Bras (dernier signe, BA) | Émissions 2020 / 2021 | 2020 | 2021 |
|---|---:|---:|---:|
| CUT local | — | 56,819 % | **53,813 %** |
| Local, contact | 4 111 / 3 777 | 56,843 % | 53,768 % |
| Local, vide | 3 307 / 3 315 | 56,868 % | 53,792 % |
| Global, contact | 4 592 / 4 241 | 56,843 % | 53,802 % |
| Global, vide | 3 826 / 3 786 | **56,918 %** | 53,782 % |

Le +0,099 point 2020 du global strict (78 réparations, 69 dommages) a une borne −0,093 point, et disparaît en 2021 (66/69). Le contrôle âge ne change pas cette conclusion. La mémoire est ici une vraie différence de segmentation à contact égal, pas un signal de prévision. UTC et préfixe vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni réserve.
