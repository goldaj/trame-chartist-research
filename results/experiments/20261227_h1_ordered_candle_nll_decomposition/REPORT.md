# Décomposition de l'amélioration de NLL — bougie H+1

Préenregistrement [`a4b8ba77a4cd2d059ae8f5acc10a16ea41bf58aa`](https://github.com/goldaj/trame-chartist-research/commit/a4b8ba77a4cd2d059ae8f5acc10a16ea41bf58aa). 7 replays du lot H+1 existant, 8758 TRAIN / 2924 DEV, deux segments 1462 chacun. Métriques initiales identiques exactement, deux exécutions identiques, identité de chaîne vérifiée à chaque origine. Réserve fermée.

| Bras (vs produit de même conditionnement) | Gain NLL joint | Gain direction | Borne direction | Gain forme conditionnelle | Borne forme | Part forme % |
|---|---:|---:|---:|---:|---:|---:|
| MASK-ROOT | 0.0373382 | 0.0000538 | -0.0000421 | 0.0372844 | 0.0371940 | 99.856 |
| JOINT-ROOT | 0.0563425 | 0.0000026 | -0.0000015 | 0.0563399 | 0.0504399 | 99.995 |
| MASK-CURRENT | 0.0369999 | 0.0000397 | -0.0002160 | 0.0369602 | 0.0366533 | 99.893 |
| JOINT-CURRENT | 0.0542780 | -0.0000108 | -0.0001012 | 0.0542888 | 0.0484446 | 100.020 |

Nats, borne 5% descriptive par blocs horaires segmentés. Le masque conditionnel améliore la perte jointe de 0,0369999 nats, dont **99,893 %** est attribuable à la forme low/high/close conditionnellement au sens. Gain direction 0,0000397, borne −0,0002160. La distribution jointe conditionnelle améliore la perte globale mais détériore très légèrement la perte directionnelle (forme >100% du gain). Aucun des quatre gains directionnels n'a de borne positive.

Cela confirme le mécanisme de l'analyse quotidienne sur une cohorte temporelle différente : 98,68 % du gain du masque conditionnel J+1 correspondait à la forme, contre 99,89 % ici. Ce n'est pas une validation indépendante de capacité prédictive ni une limite théorique. Les tokens structurés peuvent mieux décrire l'état suivant sans résoudre la question de sa direction. Mesurer séparément BA, NLL du sens et NLL conditionnelle de forme; ne pas rémunérer la seule cohérence jointe dans une sélection de grammaire qui vise la direction. Aucune promotion.

Source Bitstamp native (empreintes du protocole), aucun prix ou résultat individuel publié. Code reproductible avec les quatre répertoires H1 du lot initial.
