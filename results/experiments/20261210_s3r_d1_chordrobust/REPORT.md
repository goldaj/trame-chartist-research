# D1-926 · CORDE RÉSISTANTE

1 516 coupes résistent au retrait d'un point intérieur, sans redéfinir la bougie ou l’horloge. Le bras sans retrait reproduit D1-924.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Résiste à un point | 1 516 | 53,944 % | 51,935 % |
| Sans retrait, toutes dates | 1 788 | 53,715 % | 53,740 % |
| Sans retrait, même masque | 1 516 | 54,537 % | 52,528 % |
| Résiste à deux points | 962 | 53,529 % | 53,842 % |
| Un point, colinéarités admises | 1 267 | 54,097 % | 53,012 % |
| Durée sur la coupe | 1 516 | 53,758 % | 52,765 % |
| Marginales | 0 | 54,130 % | 53,630 % |

Écart principal −0,576 point, IC95 % mensuel [−1,482 ; +0,332]. Le témoin sans retrait sur masque commun dépasse de seulement +0,017 point TWIN avec le TRAIN long et perd 1,992 point avec le court. La fiabilité géométrique ne donne aucun gain de direction robuste, et le témoin ne devient pas candidat juste parce que son chiffre long est le plus haut. Même famille, même réserve fermée.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/aae7b8cdb06136735a59f0c2042bd92db4a0203f), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/chordrobust_d1_926.py /tmp/trame-d926`. Aucun prix ou cas publié, aucune réserve.
