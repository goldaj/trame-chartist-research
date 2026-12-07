# D1-360 · MARGINLEDGER : confiance et décisions s’opposent aussi à J+1

Audit sans ajustement des 1 826 origines communes de cinq cycles, avec le témoin CUT horaire seul dans D1-353. Variations de Brier en millionièmes de score brut ; une baisse est favorable. Chaque variation se décompose exactement entre prévisions dont le sens reste inchangé et prévisions inversées.

| Bras | Direction J+1 | Delta Brier total | Confiance seule | Décisions inversées |
|---|---:|---:|---:|---:|
| 352 Comité découpé par désaccord | 54,394 % | −194,56 | −139,32 | −55,25 |
| 353 Comité, trois marges | 54,817 % | +52,82 | +62,41 | −9,59 |
| 353 CUT horaire seul | 54,919 % | +46,04 | +59,01 | −12,97 |
| 355 Reliquat | 52,520 % | +514,39 | +175,50 | +338,88 |
| 356 Fusion adjacente | 52,436 % | −80,13 | −376,13 | +296,00 |
| 358 Écho non linéaire | 52,877 % | +619,12 | +277,77 | +341,35 |

Comme dans [l’audit H1](../20261207_s3r_exotic_marginledger/REPORT.md), la fusion adjacente obtient un Brier nominalement meilleur malgré un recul de direction : les corrections sans bascule gagnent 376,13 millionièmes (IC descriptif [−730,36 ; −21,87]) mais les cas inversés en reperdent 296,00 (IC [+88,61 ; +510,64]). L’écart total est compatible avec zéro. Le CUT horaire seul est le cas inverse : quelques bascules contribuent favorablement, mais son changement de confiance plombe le Brier total. Ce contraste n’est pas une validation du pont horaire ni une proposition de changer le seuil de TWIN (54,521 %).

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/marginledger_d1.py), [agrégats et empreintes](metrics.json). Deux répliques identiques ; reconstitution additive, seuil et égalités contrôlés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/marginledger_d1.py`. Aucune sortie individuelle publiée, réserve fermée.
