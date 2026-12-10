# D1-921 · FRONTIÈRE SANS REPLI

La disparition de toutes les anciennes séparations optimales donne 647 fermetures (35,4 %). La bascule du représentant gauche est plus fréquente (1 137). La règle principale fait mieux que le représentant évalué sur les mêmes fenêtres, mais moins bien que la durée seule et TWIN.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Frontière sans repli | 647 | 54,114 % | 54,130 % |
| Représentant gauche | 1 137 | 53,902 % | 54,206 % |
| Représentant gauche, masque apparié | 647 | 53,834 % | 53,969 % |
| Bascule de parité | 77 | 54,198 % | 53,723 % |
| Durée sur la coupe | 647 | 54,173 % | 54,155 % |
| Marginales | 0 | 54,198 % | 53,672 % |

Frontière moins TWIN : −0,407 point, IC95 % apparié mensuel [−1,424 ; +0,624]. Le gain descriptif de +0,280 point contre le représentant gauche à masque identique n'est pas un gain contre la référence. La règle de fermeture, à elle seule, ne justifie pas le compromis sur ce corpus. Seuil de 60 % non atteint, aucune modification du registre canonique.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/1b8972af89cf100953e1e0e8327eea3559f7c368), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/norepli_d1_921.py /tmp/trame-d921`. Aucun prix ou cas publié, aucune réserve.
