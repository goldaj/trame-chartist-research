# Horloges intercalées du mot antérieur des pairs

Préenregistrement `13c60f2fc2321e74fc87ce24835f3e3f5b8374df`, 19 683 fixtures, 157 464 préfixes, 16 SHA-256 natifs vérifiés, 64 évaluations. 346/711 TRAIN puis 365/731 DEV, quatre cibles corrélées. Même support pour tous les bras. Les mots des pairs se ferment indépendamment, sans anticiper leur prochaine réponse.

| Cible/fenêtre | LAST | COUNT | CYCLIC | PHASE0 | FIX4 | DISAGREE | FRESH | LAG-FRESH |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.968 | 55.627 | 50.726 | 54.679 | 50.410 | 53.417 | 51.904 |
| ETH 2019 | 56.510 | 53.396 | 51.111 | 51.054 | 53.277 | 52.494 | 50.319 | 53.218 |
| XRP 2019 | 58.100 | 56.689 | 49.706 | 57.300 | 56.124 | 54.336 | 54.306 | 58.356 |
| LTC 2019 | 53.709 | 53.724 | 50.443 | 52.200 | 52.650 | 52.508 | 58.881 | 51.682 |
| BTC 2020 | 57.362 | 59.011 | 58.085 | 57.279 | 50.777 | 58.091 | 53.507 | 52.778 |
| ETH 2020 | 55.271 | 55.506 | 53.905 | 54.649 | 57.068 | 55.713 | 55.272 | 54.401 |
| XRP 2020 | 56.684 | 57.029 | 53.101 | 55.368 | 55.731 | 59.096 | 57.353 | 55.537 |
| LTC 2020 | 53.245 | 51.533 | 54.334 | 52.917 | 51.383 | 51.827 | 52.536 | 49.733 |

BTC 2020/21 : 344/555/546 fermetures CYCLIC/PHASE0/FIX4 cumulées sur trois pairs ; fraîcheur âge≤1, nombre de pairs frais 0/1/2/3 les 240/320/145/26 jours. CYCLIC BA 58,085 % vs COUNT 59,011 %, pourtant +2 correctes nettes (borne BA −4,433 pp); pas d'amélioration de la métrique principale. DISAGREE 58,091 % (−4 nettes) ; FRESH 53,507 % (−44). XRP DISAGREE 59,096 % vs COUNT 57,029 % (+20 nettes, borne +0,269 pp) mais 2019 54,336 % vs 56,689 (−8 nettes). LTC FRESH 2019 58,881 % vs COUNT53,724 (+19, borne +2,501 pp) puis 52,536 % en 2020/21 contre LAST53,245. Pas de généralisation ni promotion. Les scores COUNT sur l'amorce18 ne sont pas tous ceux d'autres cohortes, comparaisons strictement appariées ici. Champs JSON any_vs_max, any_vs_res, vsMAX, vsRES hérités du format et désignent CYCLIC/PHASE0/DISAGREE. Sources Bitstamp historiques déjà disponibles pour recherche non commerciale, aucune réserve ni nouveau prix individuel publié. Rejouer `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`; empreintes dans code.