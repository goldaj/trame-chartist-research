# D1-924 · PIVOTS DE VISIBILITÉ DISJOINTS

La disjonction ferme sur 1 788 journées et bat le témoin de simple coexistence (sur toutes les dates et sur même masque). Mais ni l'ajout du motif ni cette variante de durée ne battent TWIN.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Pivots disjoints | 1 788 | 53,715 % | 53,740 % |
| Coexistence libre | 1 821 | 52,792 % | 52,240 % |
| Coexistence, même masque | 1 788 | 53,377 % | 52,690 % |
| Colinéarités admises | 1 766 | 54,021 % | 53,867 % |
| Durée sur la coupe | 1 788 | 54,165 % | 53,851 % |
| Marginales | 0 | 53,809 % | 53,630 % |

Écart principal −0,805 point, IC95 % par mois [−1,908 ; +0,318]. Le résultat quotidien ne soutient pas le petit excédent exploratoire observé à H+1. Ce sont deux horizons différents, pas une confirmation indépendante. Port de la même grammaire, aucun résultat par cas.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/9bf47f42c6568431a0cbf320660ced172eac33ec), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/dualvis_d1_924.py /tmp/trame-d924`. Aucun prix ou cas publié, aucune réserve.
