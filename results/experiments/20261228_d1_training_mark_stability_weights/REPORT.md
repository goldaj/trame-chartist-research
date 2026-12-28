# Pondération TRAIN par stabilité du prix repère — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/45a0883ad90f9c755cf6709f4c652f96a7f0baf3/results/experiments/20261228_d1_training_mark_stability_weights/PROTOCOL.md). Transport de la famille H+1 sans retune. 2 500 fixtures d'invariance affine et conservation des masses. 60 évaluations sur six fenêtres historiques strictement appariées. Cible inchangée, pas de filtrage. Les marques alternatives (milieux high/low) ne sont pas un bid/ask. Les informations de la bougie suivante servent exclusivement aux poids des exemples TRAIN déjà résolus.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 53,068 | 46,597 | 55,632 | 51,005 | 57,362 |
| LAST-START | 44,059 | 46,932 | 53,403 | 44,368 | 48,995 | 42,638 |
| LAST-ARRIVE | 44,059 | 53,068 | 46,597 | 44,368 | 51,005 | 57,362 |
| LAST-JOINT | 44,059 | 46,932 | 53,403 | 44,368 | 48,995 | 42,638 |
| LAST-ROT | 44,059 | 46,932 | 53,403 | 44,368 | 48,995 | 42,638 |
| RICH | 47,065 | 45,705 | 46,832 | 53,238 | 49,564 | 50,568 |
| RICH-START | 47,414 | 44,515 | 50,961 | 47,094 | 44,739 | 44,449 |
| RICH-ARRIVE | 47,065 | 45,705 | 46,832 | 47,436 | 51,109 | 50,568 |
| RICH-JOINT | 47,414 | 44,515 | 51,959 | 44,368 | 46,284 | 44,744 |
| RICH-ROT | 47,065 | 46,410 | 50,683 | 47,094 | 50,439 | 44,869 |

BA en %. TRAIN 1092 à 2918, DEV 365 à 731 jours selon fenêtre. TWIN gelé 56,317% seulement descriptif.

## Résultat

- **Pas de transport.** En 2020/21, LAST-START et LAST-JOINT basculent tous les jours vers le signe inverse du LAST ordinaire (57,362 → 42,638 %), exactement comme LAST-ROT. L'effet attribué au poids est donc un changement global d'orientation déjà reproduit par le contrôle.
- RICH-JOINT fait 51,959% en 2017 contre RICH 46,832%, +5 décisions correctes nettes, borne unilatérale de BA +2,271 points contre RICH mais −1,068 contre ROT. En 2020/21, RICH-JOINT 44,744% contre RICH 50,568%, −61 décisions correctes nettes. Même la direction de l'effet ne se transporte pas.
- RICH-ARRIVE en 2019 51,109% contre RICH 49,564%, +5 nettes, borne −0,496 point ; en 2020/21 exactement les mêmes décisions que RICH. RICH-START en 2018 perd 20 correctes ; JOINT perd 31.
- Identité utile : pour LAST, ROT préserve exactement les masses de chaque case label×LAST, donc ses fréquences pondérées sont celles de JOINT, à arrondi près. La comparaison JOINT−ROT n'est informative sur l'attribution que lorsque la partition du token est plus fine que les strates de rotation.
- 1900/2918 exemples TRAIN de la dernière fenêtre ont les trois marques concordantes. Cette stabilité ne suffit pas à isoler une classe directionnelle exploitable. Le protocole ne retient aucun bras, aucun seuil 60% confirmé.

Reproduction : `node evaluate.js <CSV_borné_2012_2021>` (UTF-8 LF, FNV-1a contrôlé). Agrégats uniquement. Aucun prix, prévision par date, poids individuel ou réserve publié. 
