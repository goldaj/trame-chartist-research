# D1-919 · COIN-MASSE

# D1-919 · Coin-masse

Le [protocole](PROTOCOL.md) a été publié avant l'ajustement (`91a52cb51f349ac86c1d3e06ed5caf68d43ef3b0`). Sept corps horaires observables à J−2, port sans retouche de H1-1006. Les témoins distinguent une sélection de dates et le déplacement de la coupe.

| Règle | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Coin-masse | 194 | 54,360 % | 53,122 % |
| Première boîte, mêmes dates de coupe | 194 | 54,300 % | 53,029 % |
| Première boîte, toutes dates | 967 | 53,699 % | 53,410 % |
| Distance positive sans géométrie | 966 | 53,368 % | 53,528 % |
| Durée sur la coupe | 194 | 54,266 % | 53,207 % |
| Marginales | 0 | 54,266 % | 53,444 % |

Coin-masse contre TWIN : −0,161 point (IC95 % par mois [−0,838 ; +0,549]). L’avantage descriptif de +0,059 point contre le témoin apparié ne suffit pas : ni l'un ni l'autre ne dépasse TWIN. 45 directions modifiées sur 1 826 dans le bras principal long.

Précontrôle UTC (y compris les deux dates de changement d'heure) réussi ; deux exécutions donnent les mêmes fichiers de métriques et de prévisions privées. Réserve fermée ; aucun accès 2022–26 ni diffusion de résultats par cas. Même grammaire canonique, un cycle quotidien de plus.

Reproduire avec corpus épinglé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/hiddenmass_d1_919.py /tmp/trame-d1-919`.


[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/91a52cb51f349ac86c1d3e06ed5caf68d43ef3b0), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/hiddenmass_d1_919.py /tmp/trame-d919`. Aucun prix ou cas publié, aucune réserve.
