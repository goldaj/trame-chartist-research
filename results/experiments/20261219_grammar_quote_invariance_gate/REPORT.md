# BTC en dollars ou en euros : 510 sens horaires différents
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux paires **natives Bitstamp**, 4 344 clôtures UTC de janvier à juin 2018 sur les mêmes horodatages. Des 4 343 directions consécutives, **510 diffèrent (11,74 %)** ; 506 sont strictement opposées et quatre comprennent une égalité.

| Amplitude du mouvement USD, du plus faible au plus fort | Désaccords |
|---|---:|
| Premier quart | 393/1 086 (36,19 %) |
| Deuxième quart | 102/1 085 (9,40 %) |
| Troisième quart | 14/1 086 (1,29 %) |
| Dernier quart | 1/1 086 (0,09 %) |

La simple multiplication par un facteur positif constant ne change pas le sens ; un facteur de conversion variable peut le faire. Les paires effectivement cotées diffèrent aussi par leurs échanges, liquidités et arrondis : les désaccords ne constituent pas une mesure de l'effet FX pur. Environ trois quarts des désaccords sont concentrés dans le plus petit quart de mouvements USD. Utile pour les essais en euros ou en onces d'or : **conserver la cible USD si l'on veut mesurer son amélioration**, et tester la cotation alternative comme entrée ou comme cible séparée. Ne pas réétiqueter les hausses faibles. Aucun modèle, aucun score de prévision, aucune réserve.
Double rejeu identique : `6426aed758039d6a6b28488174d0be5f469d5eec3412155ee8ddbec5106138cb` ; `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_USD_2018 BTC_EUR_2018`.