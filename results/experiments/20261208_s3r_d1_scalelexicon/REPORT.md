# D1-632 SCALELEXICON : transfert H1→H2 descriptivement possible, pas de signal J+1

| Bras | Exactitude symbole H2 | Bits par symbole | Exactitude équilibrée J+1 |
|---|---:|---:|---:|
| Entraîné en H1 | 48,90 % | 1,40317 | 53,216 % |
| H1, inversion mèche H2 | 49,22 % | 1,40616 | 53,326 % |
| Entraîné en H2 | 48,61 % | 1,40359 | 53,266 % |
| Fréquences de classes H2 | 46,35 % | 1,41332 | 53,088 % |
| Marges seules | — | — | 53,902 % |
| TWIN | — | — | 54,521 % |

Sur 6 824 symboles, la petite différence brute de log-loss H1 contre H2 (−0,00042 bit) ne démontre ni supériorité ni équivalence. Le témoin à mèche inversée fait mieux en exactitude auxiliaire et moins bien en perte logarithmique. À J+1, 98 corrections pour 121 dégradations ; −1,305 point face à TWIN (IC 95 % apparié [−2,792 ; +0,210]). Face au lexique natif, −0,051 point [−0,437 ; +0,370]. Les couvertures et nombres d'exemples sont les mêmes, mais la durée calendaire des fenêtres H1/H2 diffère (16 h et 32 h). Pas de revendication d'invariance.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/scalelexicon_d1.py) · [Métriques](metrics.json). Deux runs CPU 7,60 et 6,44 s ; métriques et archive privée identiques octet pour octet. Commande depuis le cache épinglé : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/scalelexicon_d1.py OUT`. Pas de prix ni prévision par origine publiés, réserve fermée.
