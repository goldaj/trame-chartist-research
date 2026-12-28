# Attribution du gain local ETH BREADTH-RUN : un seul pas suffit

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d3635a53b442852826596df0c88aeb5b4973f83f/results/experiments/20261228_world_d1_peer_persistence_ablation/PROTOCOL.md). 64 évaluations, 32 diagnostics des années séparées (4 bras × 4 actifs × 2 années sans refit), 64 fixtures transitions, 80 vérifications BA/brut exactement reproduites pour les cinq bras repris. Ablation post hoc, non recherche d'un seuil de promotion.

| Actif | DEV | LAST | COUNT | BREADTH-RUN | MAJ-RUN | STEP | PREV | SWITCH | AGE-LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,106 | 51,223 | 51,853 | 53,597 | 52,451 | 51,309 |
| ETH | 2019 | 56,510 | 53,396 | 53,983 | 51,847 | 54,248 | 51,632 | 54,042 | 55,148 |
| XRP | 2019 | 58,100 | 56,689 | 57,466 | 56,946 | 57,466 | 56,365 | 56,968 | 57,798 |
| LTC | 2019 | 53,709 | 53,724 | 49,962 | 53,483 | 52,613 | 54,520 | 53,453 | 50,691 |
| BTC | 2020–21 | 57,362 | 59,011 | 54,194 | 51,791 | 54,194 | 52,539 | 58,986 | 52,064 |
| ETH | 2020–21 | 55,271 | 55,506 | 57,496 | 57,579 | 57,496 | 57,468 | 54,441 | 56,652 |
| XRP | 2020–21 | 56,684 | 57,538 | 56,339 | 54,704 | 55,996 | 53,262 | 57,507 | 56,693 |
| LTC | 2020–21 | 53,245 | 51,533 | 52,280 | 54,110 | 52,021 | 52,379 | 51,586 | 51,925 |

BA en %. **Sur ETH 2020–21 STEP reproduit exactement les 731 décisions de BREADTH-RUN (57,496 %, +16 correctes nettes et borne+0,594 pp vs COUNT)**. En 2020 57,535 contre COUNT55,848, +7 nettes; en2021 57,458 contre55,163, +9 nettes. Mais l'information contenue est simplement "même nombre de hausses que la veille". Il n'est donc pas nécessaire d'invoquer un âge long ni une frontière dynamique pour expliquer le gain. Le nombre de jours STEP=1 est173, seuls9 atteignent âge≥4. PREV57,468, proche en BA mais décisions différentes et borne différentielle négative; SWITCH54,441 et AGE-LAG56,652. En2019 STEP54,248 sous LAST56,510 et borne négative vsCOUNT53,396. BTC récent BREADTH/STEP exactement mêmes décisions également, 54,194 vs59,011, −44 nettes; SWITCH58,986 presque COUNT sans gain. 

La donnée causalement suffisante pour STEP est le couple de compte de pairs t et t−1. Les 64 fixtures couvrent les combinaisons possibles d'identités ; remplacement à compte égal implique STEP, réciproque fausse. Les cas qui semblent confirmer ETH en 2020 et2021 ne sont pas indépendants : même fit et années DEV déjà explorées. Le gain est attribuable à la version à un pas sur cette cohorte, mais la cause de marché n'est pas établie; aucune confirmation indépendante ni transport sur BTC. Ne pas rechercher d'autre seuil d'âge sur ces années.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. 16 SHA historiques, même support, sources Bitstamp qualifiées non commerciales, aucun nouvel accès ni prix/poids exportés. TWIN gelé non apparié, réserve fermée.
