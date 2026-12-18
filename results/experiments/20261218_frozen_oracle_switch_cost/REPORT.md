# TRAME : combien de changements d'expert faudrait-il avec les réponses ?

**Diagnostic à réponses connues, pas une prévision.** Sur le petit panel d'experts gelés, on demande à un oracle de choisir le meilleur chemin de commutations, avec chaque frontière de bougie disponible. Le coût compte les changements d'identité d'expert (même si deux experts ont parfois la même prédiction), pas le nombre de signes de prévision modifiés.

| Horizon sur BTC 2020/21 | Meilleur expert fixe | Dernier budget sous 60 % | Premier budget à 60 % | Oracle sans limite |
|---|---:|---:|---:|---:|
| H+1, 17 520 heures | 55,3080 % | 121 : 59,9951 % | **122 : 60,0176 %** | 75,2106 % |
| J+1, 731 jours | 56,3169 % | 4 : 59,9846 % | **5 : 60,3615 %** | 74,7540 % |

Le contraste suggère **deux recherches différentes** : sur ce lot, H+1 demande au moins 122 changements parfaitement placés sur le panel ; J+1 dispose d'un chemin court mais choisi a posteriori. À J+1, quatre changements restent sous le seuil même si le score s'arrondit à 59,98 %. On ne sait pas anticiper ces changements ; ni 60 % ni le plafond de l'oracle ne sont des performances atteintes hors échantillon. Le compteur peut changer avec le panel et les dates. Il ne justifie pas un réajustement sur les mêmes années, ni l'ouverture de la réserve.

La récurrence maximise, pour chaque expert et budget, le poids cumulé sous continuation ou changement. Elle a été recoupée avec une énumération exhaustive synthétique. Calcul en entiers avec dénominateur commun, seuil testé exactement, données BTC 2020/21 seulement après contrôle des empreintes. L'exécution ne revient qu'à scorer des prédictions gelées et ne publie pas les changements ni les séries individuelles.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
