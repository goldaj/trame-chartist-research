# Décomposition ouverture/corps — transport J+1

Préenregistrement [`f7af8a121f96a6d6d4c0a078dfb4942a58220b7b`](https://github.com/goldaj/trame-chartist-research/commit/f7af8a121f96a6d6d4c0a078dfb4942a58220b7b). 42 ajustements, 1728 triplets de prix synthétiques PASS ; deux rejeux exacts. Source Bitstamp D1 2012–2021, empreinte et attribution au protocole. Réserve fermée.

| TEST | TRAIN | N | Signe corps/close discordant | Gap nul | LAST | BODY | GAP | LAST-BODY | LAST-GAP | JOINT | DOM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 721 | 365 | 2 | 182 | 44.059 | 43.760 | 50.141 | 43.760 | 50.141 | 45.268 | 44.042 |
| 2016 | 1086 | 366 | 7 | 164 | 53.068 | 52.106 | 48.828 | 52.592 | 48.828 | 48.828 | 50.815 |
| 2017 | 1452 | 365 | 4 | 97 | 46.597 | 47.272 | 49.620 | 47.042 | 51.020 | 51.020 | 47.026 |
| 2018 | 1817 | 365 | 0 | 85 | 44.368 | 50.000 | 52.469 | 50.000 | 54.014 | 54.014 | 49.721 |
| 2019 | 2182 | 365 | 0 | 47 | 51.005 | 51.005 | 53.176 | 51.005 | 50.538 | 50.538 | 50.739 |
| 2020–21 | 2547 | 731 | 1 | 56 | 57.362 | 57.488 | 49.313 | 57.362 | 53.220 | 53.220 | 57.362 |

BA en %. Borne appariée descriptive vs LAST :

| TEST | BODY | GAP | JOINT |
|---|---:|---:|---:|
| 2015 | -1.176 | 2.356 | -1.459 |
| 2016 | -2.205 | -10.696 | -10.696 |
| 2017 | -0.229 | -2.107 | 0.451 |
| 2018 | 2.552 | 4.175 | 5.370 |
| 2019 | 0.000 | -3.167 | -3.862 |
| 2020 | 0.000 | -12.009 | -6.861 |

Le détail du corps et close-to-close concordent sur 730/731 jours récents (99,863 %), plus qu'à H+1 sur l'autre lot. Leur jointure et DOM reproduisent exactement LAST sur les mêmes jours ; BODY seul change une décision, avec une réparation et borne nulle. Le gap non nul devient beaucoup plus fréquent alors que le signe discordant reste très rare ; ce constat ne permet pas de conclure à un changement de mécanisme des transactions. GAP et JOINT récents dégradent : 49,313 % et 53,220 % vs LAST 57,362 %, respectivement 123/206 et 62/102 réparations/dommages. En 2018 les corps et close-to-close concordent sur tous les TEST, mais des décisions diffèrent parce que l'apprentissage et l'alphabet diffèrent. Les gains descriptifs sur LAST mal orienté en 2017/18 ne se transportent pas. Ne pas traiter la rare discordance comme un signal validé.

Reproduction : `node runner.js <CSV borné exact>`. Aucun fit de la réserve, pas de prédictions individuelles. TWIN n'est pas apparié. Il s'agit d'un port de famille connue, pas une grammaire indépendante supplémentaire. Aucune promotion.
