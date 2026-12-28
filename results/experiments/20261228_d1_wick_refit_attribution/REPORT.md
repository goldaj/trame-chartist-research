# Attribution du changement de mèche au décodeur · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json), commit préalable `7d679e3ca25cc28019e153c9bdd259e8ef02dee1`. 102 évaluations, 54/54 BA précédentes reproduites, 48 nouvelles combinaisons croisées, deux replays identiques. Précontrôle : 525 fixtures, 48/48 croisements respectent la borne des bascules à tête figée, qui ne dépasse jamais les codes réellement modifiés. Ce diagnostic ne crée pas une nouvelle règle de sélection.

## TEST 2020–21 · 9 codes modifiés sur 731 origines

| Tête TRAIN → émission TEST | BA (%) | Bascules vs même tête | R/H vs même tête | Bascules vs même émission réajustée |
|---|---:|---:|---:|---:|
| WICK→LOG | 51,155 | 3 | 1/2 | 0 |
| LOG-WICK→ABS | 51,256 | 3 | 2/1 | 0 |
| JOINT→LOG | 57,362 | 0 | 0/0 | 236 |
| LOG-JOINT→ABS | 51,256 | 3 | 2/1 | 233 |
| MIRROR-WICK→LOG | 56,207 | 3 | 2/1 | 229 |
| MIRROR-LOG-WICK→ABS | 51,855 | 9 | 2/7 | 223 |
| MIRROR-JOINT→LOG | 56,207 | 3 | 2/1 | 228 |
| MIRROR-LOG-JOINT→ABS | 51,729 | 9 | 2/7 | 222 |

**JOINT→LOG** conserve exactement les 731 décisions de JOINT (57,362 %) et diffère de 236 décisions de LOG-JOINT (51,155 %). La perte récente est donc entièrement attribuable au changement de tête dans cette direction du croisement : les 9 substitutions de code seules ne changent aucune décision à tête JOINT constante. En sens inverse, LOG-JOINT→ABS ne change que trois prévisions par rapport à LOG-JOINT et reste à 51,256 %. Mécaniquement, à tête commune, une clé inchangée donne une probabilité inchangée. MIRROR-JOINT→LOG modifie uniquement trois décisions dont deux réparées et une détériorée ; borne −0,298 pp vs même tête. Il diffère néanmoins de 228 décisions de MIRROR-LOG-JOINT après réestimation. Borne +0,830 pp contre cette tête plus faible, pas une amélioration contre LAST. Pas de nouvelle information établie sur les 228 origines.

## Transport et limites

En 2016, deux codes seulement modifiés, mais plus de 200 bascules liées au refit pour les modèles non miroir. En 2017, LOG-WICK→ABS et LOG-JOINT→ABS gagnent six réponses brutes contre leur tête multiplicative à émission native (borne +0,571 pp), sans avantage robuste contre la version arithmétique. En 2018, les croisements donnent exactement les mêmes décisions que leur témoin d'émission réajustée : il s'agit d'un cas où les différences se limitent à l'émission. Conserver les deux comparaisons dans tout nouveau pilote ; une attribution uniforme de l'effet au codage serait erronée. Aucune promotion ni retuning, réserve fermée, CUT/TWIN non appariés.
