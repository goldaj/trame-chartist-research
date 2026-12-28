# H+1 · Horloge des longueurs monotones : témoin retardé identique

[Protocole](PROTOCOL.md) pré-enregistré au commit `79f757a480313a8df9ec1d3fd900bc4f183673ad` ; 16 SHA, deux replays identiques, 4096 mots, 49152 préfixes, 964 événements (482/482), 1180 différences de dernier type sous renversement. 8 734 TRAIN, 1 438 + 1 438 DEV, 18 évaluations. Réserve fermée.

| Fenêtre | Bras | BA % | Borne basse vs LAST (pp) | Réparation / nuisance vs LAST | Borne vs COUNT8 (pp) | Borne vs LAGTYPE (pp) | Non vus TRAIN |
|---|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55.015 | 0.000 | 0/0 | -0.202 | -0.296 | 0 |
| 2019AugSep | COUNT8 | 55.082 | 0.000 | 1/0 | 0.000 | -0.264 | 0 |
| 2019AugSep | RUNAGE | 55.015 | 0.000 | 0/0 | -0.202 | -0.296 | 0 |
| 2019AugSep | ALL3 | 55.015 | 0.000 | 0/0 | -0.202 | -0.296 | 0 |
| 2019AugSep | EVENT | 55.015 | 0.000 | 0/0 | -0.202 | -0.296 | 0 |
| 2019AugSep | LASTTYPE | 55.103 | -0.066 | 4/3 | -0.194 | 0.000 | 10 |
| 2019AugSep | LASTAGE | 55.015 | 0.000 | 0/0 | -0.202 | -0.296 | 0 |
| 2019AugSep | JOINT | 55.103 | -0.066 | 4/3 | -0.194 | 0.000 | 10 |
| 2019AugSep | LAGTYPE | 55.103 | -0.066 | 4/3 | -0.194 | 0.000 | 11 |
| 2019NovDec | LAST | 56.893 | 0.000 | 0/0 | 0.000 | -0.767 | 0 |
| 2019NovDec | COUNT8 | 56.753 | -0.287 | 0/2 | 0.000 | -0.916 | 0 |
| 2019NovDec | RUNAGE | 56.893 | 0.000 | 0/0 | 0.000 | -0.767 | 0 |
| 2019NovDec | ALL3 | 56.893 | 0.000 | 0/0 | 0.000 | -0.767 | 0 |
| 2019NovDec | EVENT | 56.893 | 0.000 | 0/0 | 0.000 | -0.767 | 0 |
| 2019NovDec | LASTTYPE | 57.186 | -0.014 | 10/6 | 0.058 | 0.000 | 26 |
| 2019NovDec | LASTAGE | 56.893 | 0.000 | 0/0 | 0.000 | -0.767 | 0 |
| 2019NovDec | JOINT | 57.186 | -0.014 | 10/6 | 0.058 | 0.000 | 26 |
| 2019NovDec | LAGTYPE | 57.186 | -0.014 | 10/6 | 0.058 | 0.000 | 27 |

## Décision

54 puis 63 événements au total, 442 et 508 origines récentes avec mémorisation. LASTTYPE, JOINT et LAGTYPE produisent exactement les mêmes décisions sur les deux fenêtres (7 puis 16 divergences contre LAST). Les quatre cellules de LASTTYPE vues en TRAIN sur six nominales laissent 10 puis 26 origines nouvelles : malgré une hausse ponctuelle de 55,015 à 55,103 et de 56,893 à 57,186 %, la borne contre LAST reste négative et le témoin retardé ne change **aucune** direction. Les probabilités évoluent encore : JOINT améliore NLL de 0,688567 à 0,687937 en août–septembre mais l'aggrave de 0,683715 à 0,684263 en novembre–décembre. Pas de preuve d'information propre à l'instant de l'événement. RUNAGE, ALL3, EVENT, LASTAGE reproduisent LAST. COUNT8 ici compte les signes exacts, non les signes de rendements quantifiés d'une étude antérieure ; ne pas assimiler les résultats.

Conclusion : ni transport robuste, ni confirmation de 60 %. Ne pas réajuster l'horloge sur ces lots. À distinguer d'une mesure de durée continue ou d'un encodage de transitions dont le témoin retardé n'est pas alias. Score CUT gelé 55,308 % descriptif seulement ; pas de comparaison appariée aux prédictions gelées. Aucun poids, prix ni prévision individuelle. [Code](replay.py) · [Agrégats](metrics.json).
