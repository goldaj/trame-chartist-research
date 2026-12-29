# Capacité marginale des excursions : le menu couvre déjà presque toutes les erreurs

[Protocole diagnostic](CAPACITY_PROTOCOL.md) · [Code](capacity.js) · [Agrégats](capacity_metrics.json). 222/222 BA gelées reproduites, 26825 fixtures, 116 préfixes, deux replays identiques (242 et 218 ms), mêmes fenêtres et classes. Aucune nouvelle tête ou évaluation prédictive comptée, réserve fermée. Les oracles sont des bornes **à connaissance des étiquettes**, jamais des prévisions.

## Résultat principal

Les 27 parents couvrent déjà presque toutes les erreurs de LAST. Sur 2020–21 : 315 erreurs, 314 réparables par les parents (125 classe 0, 189 classe 1). Les dix nouveaux bras ajoutent **une seule** réparation classe 1, dans la zone sans sortie stricte du range ; zéro classe 0, zéro dans les 249 rentrées ou les 334 sorties sans rentrée. Le plafond rétrospectif passe de **99,874 % à 100 %**, pas la précision réelle. Les huit décalages synchrones des dix bras ajoutent aussi cette unique correction. Aucune raison de chercher une autre grammaire dans le seul but d'augmenter un plafond déjà saturé.

| Fenêtre | LAST % | Erreurs par classe 0/1 | Parent réparables | Nouvelles exclusives | Oracle parent % | Oracle total % | Témoins décalés ≥ ajout réel |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44,059 | 102/102 | 101/94 | 0/5 | 97,590 | 98,920 | 8/8 |
| 2016–2016 | 46,932 | 95/95 | 93/87 | 2/5 | 97,454 | 99,286 | 8/8 |
| 2017–2017 | 53,403 | 82/82 | 82/82 | 0/0 | 100,000 | 100,000 | 8/8 |
| 2018–2018 | 55,632 | 84/78 | 84/75 | 0/3 | 99,162 | 100,000 | 6/8 |
| 2019–2019 | 48,995 | 93/93 | 93/92 | 0/0 | 99,734 | 99,734 | 8/8 |
| 2020–2021 | 57,362 | 125/190 | 125/189 | 0/1 | 99,874 | 100,000 | 8/8 |

## Partition de la fenêtre récente

| Masque | Origines 0/1 | Erreurs LAST 0/1 | Parents réparables | Ajout exclusif | Oracle limité au masque % |
|---|---:|---:|---:|---:|---:|
| Pas de sortie | 59/89 | 24/41 | 24/40 | 0/1 | 66,116 |
| Sortie puis rentrée | 120/129 | 57/51 | 57/51 | 0/0 | 72,327 |
| Sortie sans rentrée | 154/180 | 44/98 | 44/98 | 0/0 | 76,280 |

46/48 témoins de rotation atteignent ou dépassent l'ajout réel. Ces rotations sont rétrospectives, ne respectent pas une règle d'origine pour prédire et ne constituent pas des tests indépendants. Elles démontrent seulement que le plafond et la couverture brute se saturent même avec un décalage. Le verrou est la sélection prospective, pas la simple diversité des verdicts. Privilégier une règle de décision testée sur des erreurs réellement sélectionnables, ou une source nouvelle qui apporte une distinction mesurable face aux témoins. Aucun candidat promu, aucune réserve.
