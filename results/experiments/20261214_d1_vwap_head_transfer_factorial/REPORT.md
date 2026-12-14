# Occupation VWAP : modèle non linéaire et historique plus long ne sauvent pas le signal

Même lot de 362 jours 2021, TWIN **55,85 %**. Apprentissage bref : 363 jours ; long : 1 442. Aucun choix de capacité ou seuil après lecture.

| TRAIN | Tête | Terminal seul | + temps/volume |
|---|---|---:|---:|
| 2016 | Logit | 51,67 % | 51,38 % |
| 2016 | Boosting | 50,19 % | 50,53 % |
| 2013–2016 | Logit | 52,29 % | 49,18 % |
| 2013–2016 | Boosting | 50,74 % | 47,59 % |

Sur TRAIN long, les ajouts dégradent respectivement de 3,12 et 3,15 points la précision directionnelle sur ce lot. Les intervalles par semaines contiennent zéro face au témoin à trois champs. Le boosting long améliore pourtant son Brier de 0,001035 quand les champs sont ajoutés : mieux noter des probabilités n’améliore pas forcément les bascules. Aucun bras ne bat TWIN. Régimes anciens et longueur restent confondus : ne pas généraliser à « plus de données nuit toujours ». Réserve fermée.

Rejouer avec le [chargeur de l’expérience précédente](../20261214_d1_lagged_vwap_occupation/d1_lagged_vwap_occupation.py) à côté du [script](d1_vwap_head_transfer_factorial.py). [Protocole](PROTOCOL.md) · [Mesures](metrics.json).