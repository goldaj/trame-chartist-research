# D1-431 TAPECROWD
Compter les transactions Binance par forme de corps horaire Bitstamp. [Protocole](PROTOCOL.md) gelé avant calcul (`de1df45`), garde deux heures, 1 826 origines / 1 576 admissibles / 1 443 ajustables. Les parts de comptes et de volume diffèrent en moyenne de 1,69 point (trois champs conservés), avec au moins un changement de signe sur 318 fenêtres (22,04 %). C'est le nombre de transactions, pas de personnes. Les périodes non couvertes se replient sur TWIN.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Concentration des comptes | 53,122 % | 0,247715 |
| Concentration du volume | 53,165 % | 0,247723 |
| Comptes déphasés | 52,902 % | 0,247705 |
| Fréquences de forme seules | 53,173 % | 0,247722 |
| TWIN | 54,521 % | 0,247736 |

Écart face à TWIN −1,398 point (IC apparié mensuel 95 % [−2,483 ; −0,338]), écart aux témoins recoupant zéro. Brier descriptivement meilleur que TWIN, pas de gain directionnel. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/tapecrowd_d1.py) et [métriques](metrics.json), archives Binance Spot et Bitstamp épinglées. Fixtures : comptes différents à volume égal, causalité et absence d'imputation. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.tapecrowd_d1 daily431/a
```
