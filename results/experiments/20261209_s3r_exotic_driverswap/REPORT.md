# H1-853 · DRIVERSWAP

Le passage de « plus de petites transactions » à « moins de transactions mais plus grosses » au sein de deux hausses de volume ferme le token sur **1 438 des 26 067 heures** communes (5,5 %). Le score sur ce support est **55,917 %**, identique à CUT à trois décimales (16 décisions changées, différence +0,0002 point, IC 95 % par blocs mois [−0,023 ; +0,023]). Sur le MONITOR complet de 43 800 origines, **55,714 %** à trois décimales aussi, avec CUT inchangé hors support. Pas de progrès établi vers 60 %.

Même support et TRAIN long : ordre inverse 55,889 % (1 621 fermetures) ; deux hausses sans changement de moteur imposé 55,843 % (17 302) ; changement de moteur sans exiger une hausse de volume 55,859 % (7 332). TRAIN étendu en 2017 après les premières heures admissibles : 11 834 heures vs 8 584 en 2018 seulement ; +0,016 point nominal pour le candidat, pas de signal affirmatif.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes des 53 archives](metrics.json) · [Code](../../../research/token_grammar/driverswap_h1_853.py). Deux répliques identiques des métriques et sorties privées. BTC/USDT Binance comme entrée, BTC/USD Bitstamp comme cible ; les 38 166 heures de l'archive alignée ne sont pas un échantillon de confirmation indépendant. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/driverswap_h1_853.py local_driverswap
```
