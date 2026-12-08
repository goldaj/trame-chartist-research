# H1-676 CUSHINGPILOT : le gain apparent vient du témoin horloge + prix, pas du pétrole

Le signal préspécifié utilise la saturation Cushing relative au national après la diffusion des [22 premières éditions vérifiées](../20261208_s3r_exotic_cushingcoverage/REPORT.md). Aucun changement de base n'est traité comme une variation physique. 1 576 origines valides sur 1 584 théoriques, mais seulement **792 heures, 11 annonces en 2021**, passent l'embargo et les 720 heures TRAIN. Sur ces heures il y a 648 variations comparables et 72 heures avec changement déclaré de base.

| Bras | Direction équilibrée sur 792 h | Brier | Direction sur 43 800 h |
|---|---:|---:|---:|
| Niveau, variation et interaction prix | 53,082 % | 0,250041 | 55,749 % |
| Niveau et variation, sans interaction | 53,082 % | 0,250149 | 55,749 % |
| Horloge + prix, sans valeur macro | 53,082 % | 0,250188 | 55,749 % |
| CUT intact | 51,235 % | 0,250564 | 55,714 % |

Face à l'horloge + prix, l'interaction change quatre décisions : deux corrections et deux dégradations. L'écart directionnel par annonce est de zéro, IC 95 % [−0,506 ; +0,505] point. Face à CUT sur le même lot, l'écart de +1,847 points [ +1,273 ; +2,475 ] se retrouve **sans les valeurs macro**. Au total +0,035 point sur le repère avec IC mensuel commençant à zéro, pas d'amélioration confirmée. L'écart de Brier face à l'horloge + prix est descriptif (−0,000147). Onze annonces et trois mois ne constituent pas une confirmation.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/cushingpilot_h1.py). Rejeu : `python research/token_grammar/cushingpilot_h1.py exotic676/a results/experiments/20261208_s3r_exotic_cushingcoverage/metrics.json` avec dépendances projet et BLAS mono-thread. Fixtures du gate et du dénominateur, deux replays privés exacts. IC de cohorte appariés par annonce et IC global mensuel, 2 000 tirages chacun. G1/G2/CX96 non rejoués, CUT apparié. Données avant 2022 seulement, aucun ordre ni conclusion de rentabilité.
