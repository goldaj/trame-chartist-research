# D1-934 · PIVOTS MIROIRS SYNCHRONES

Sur **1 826 dates**, 394 clôtures strictement synchrones, 769 à une lettre ou moins, 1 798 avec deux clôtures sans contrainte de date. En TRAIN long, le candidat atteint **54,944 %** contre **54,521 % TWIN**, mais **55,003 % pour sa durée seule**, avec le même masque. Écart long vs TWIN +0,423 point, IC mensuel **[−0,867 ; +1,713]**. En TRAIN court, la grammaire retombe à **53,987 %**, sous TWIN. Les probabilités longues réduisent un peu le Brier (0,24755 contre 0,24774), sans gain de direction confirmé.

L'intersection avec les ancres libres synchrones est plus petite (216 cas) ; ce n'est pas le témoin de même couverture. La priorité est de comprendre l'effet de la durée sans modifier la règle d'après ces chiffres. Transfert de H1-1032, pas de nouveau mécanisme.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/89a979efcd3f1129286ffd06196181146593bcce), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/syncpivot_d1_934.py /tmp/trame-d934`. Aucun prix ou cas publié, aucune réserve.
