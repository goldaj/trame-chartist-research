# D1-920 · MÉDIANES NON COMMUTATIVES

# D1-920 · Médianes non commutatives

[Protocole](PROTOCOL.md) publié avant ajustement (`0e952de24727005e5fb75245f93fe5fb99ebc401`). Le port J+1 de H1-1008 cherche une opposition entre deux ordres de filtres médians à partir de neuf bougies horaires déjà closes. Même cohortes pour tous les bras ; les marginales restent actives sans coupe.

| Règle | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Opposition stricte | 45 | 54,097 % | 53,791 % |
| Désaccord quelconque | 232 | 54,165 % | 54,232 % |
| Écart contre la médiane directe | 750 | 53,944 % | 53,859 % |
| Durée sur la coupe stricte | 45 | 54,317 % | 53,791 % |
| Marginales | 0 | 54,198 % | 53,672 % |

L'écart principal est −0,424 point (IC95 % par mois [−1,326 ; +0,463]). Même score que la durée sous le TRAIN court, et inférieur sous le long. Le désaccord permissif n'atteint pas TWIN. La rareté de l'opposition stricte empêche d'en tirer une conclusion générale, et aucun bras ne démontre un gain. Précontrôle UTC, fixtures exhaustives et double rejeu réussis, prévisions locales égales. Pas d'accès à la réserve ni de publication par cas. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/mednon_d1_920.py /tmp/trame-d1-920`.


[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/0e952de24727005e5fb75245f93fe5fb99ebc401), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/mednon_d1_920.py /tmp/trame-d920`. Aucun prix ou cas publié, aucune réserve.
