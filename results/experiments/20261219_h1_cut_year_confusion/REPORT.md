# CUT : le recul de 2021 vient surtout des fausses hausses
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Même référence CUT. 8 760 heures par année, y compris le traitement initial du trou sans le remplir.

| Année | Hausses réelles | Hausses prédites | Rappel hausse | Rappel non-hausse | Exactitude équilibrée |
|---|---:|---:|---:|---:|---:|
| 2020 | 51,55 % | 48,98 % | 55,60 % | 58,06 % | 56,83 % |
| 2021 | 50,70 % | 51,28 % | 55,03 % | 52,58 % | 53,81 % |

Sur **−3,02 points**, **−2,74 points (91 % du recul)** viennent du rappel des non-hausses et −0,28 du rappel des hausses. Les hausses ratées ne se dégradent donc pas à la même vitesse que les hausses prédites à tort. Les deux années indépendamment rééchantillonnées par semaines donnent un écart descriptif 5–95 % de **−4,10 à −1,90 points**. C'est une caractérisation des erreurs et non leur cause. Un [simple seuil global](../20261219_h1_cut_ranking_ceiling/REPORT.md) ne résout pas ce problème même en connaissant les réponses. Prioriser un test qui distingue des fausses hausses à partir d'une information réellement disponible sans détériorer le rappel des hausses.
Aucun entraînement ni réserve, double sortie identique : `fe88a0f51dc0d96c69d1133b84bef7b5d53d8d43ccd5d2878dc1b004c0062c06`.