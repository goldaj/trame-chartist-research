# H1-1026 · Désaccord partiel des voix

Le token ferme quand deux voix issues des heures paires et impaires donnent des résultats différents selon leur ordre, sauf le long d'une droite d’états. On ne prédit pas cette droite : elle ne fait que déterminer la frontière. Reproduction des 59 049 mots et absence exacte de rang 1 modulo 3.

| Bras | Coupes / 43 800 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Différence de rang 1 | 11 063 | 55,675 % | 55,566 % |
| Désaccord quelconque | 43 259 | 55,726 % | 55,606 % |
| Désaccord quelconque, même masque | 11 063 | 55,686 % | 55,562 % |
| Différence de rang 2 | 43 243 | 55,726 % | 55,607 % |
| Durée sur la coupe | 11 063 | 55,686 % | 55,584 % |
| Marginales | 0 | 55,686 % | 55,573 % |

Écart principal −0,040 point (IC95 % par mois [−0,136 ; +0,052]). La condition mathématique modifie effectivement le découpage mais n'apporte pas de priorité prédictive : elle ne dépasse pas le témoin au même masque dans le TRAIN long, et la durée seule reste meilleure dans le court. Les deux témoins permissifs ont un léger excédent exploratoire sous le long qui s'inverse sous le court. Archives épinglées, deux exécutions identiques, réserve fermée, aucun prix ou résultat par observation. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/shear_h1_1026.py /tmp/trame-h1-1026`.
