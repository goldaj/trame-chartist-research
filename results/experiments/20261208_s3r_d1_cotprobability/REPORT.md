# D1-492 COTPROBABILITY — contrôle du gain probabiliste

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/cotprobability_d1.py). Pas de nouveau fit : mêmes prédictions [D1-491](../20261208_s3r_d1_cotgrossclause/REPORT.md), mêmes 1 826 jours et 1 059 jours ajustés. Ces derniers correspondent à 155 éditions CFTC et 39 groupes de quatre éditions au maximum.

| Comparé à | Gain en milli-bits/jour | IC95 % par mois | Baisse de Brier | IC95 % par mois |
|---|---:|---:|---:|---:|
| TWIN | +1,330 | [−0,997 ; +3,581] | 0,000463 | [−0,000332 ; +0,001226] |
| Marges | +1,197 | [−0,868 ; +3,197] | 0,000415 | [−0,000289 ; +0,001095] |
| Témoin retardé | +1,918 | [−0,763 ; +4,928] | 0,000658 | [−0,000253 ; +0,001683] |

Sur support seulement, l'IC par groupes d'éditions face à TWIN est **[−0,875 ; +5,286] milli-bits/jour**, toujours compatible avec zéro. Le gain nominal en bits est surtout de 2019 et 2021 ; 2020 négative face à TWIN. Les 220 décisions différentes de TWIN se répartissent en 110 réparations et 110 dégradations ; les classes étant de tailles différentes, cela ne donne pas une précision équilibrée égale. En contraste au premier repère, cas changés +0,793 milli-bit et inchangés +0,537 par jour de cohorte. Aucun gain probabiliste établi ; l'avantage directionnel de D1-491 sur son témoin retardé ne se transfère pas automatiquement à ces métriques.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.cotprobability_d1 daily492/a`. Deux sorties agrégées identiques octet pour octet. Réserve fermée, aucun ordre.
