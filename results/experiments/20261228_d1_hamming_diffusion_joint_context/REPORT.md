# Diffusion exacte de Hamming sur contexte riche J+1

Préenregistrement `aa3025eeb491fcaf3b1615651d6d689f59dc8723`, 504 fixtures de convolution exacte. Le noyau est calculé par passes sur chaque bit, en remplaçant les deux masses (a,b) par (a+λb,b+λa); le produit donne exactement λ^distance. LOCK exclut le bit du dernier signe, préserve cette dimension sans mélange. Les 4096 cellules potentielles sont normalisées par classe. 42 évaluations, CSV D1 2012–21 (amorce33).

| DEV | LAST | LOOKUP | DIFF25 | DIFF50 | LOCK25 | LOCK50 | REV-LOCK50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 50.568 | 49.193 | 47.814 | 47.880 | 45.154 | 48.711 |
| 2016 | 46.932 | 52.198 | 51.108 | 52.692 | 50.879 | 50.137 | 50.293 |
| 2017 | 46.597 | 51.864 | 53.972 | 55.262 | 52.942 | 54.141 | 50.777 |
| 2018 | 44.368 | 51.643 | 49.133 | 46.113 | 49.402 | 46.445 | 51.284 |
| 2019 | 51.005 | 54.825 | 52.667 | 53.065 | 52.983 | 52.135 | 47.416 |
| 2020–21 | 57.362 | 48.412 | 50.556 | 51.331 | 49.453 | 53.044 | 53.770 |

2020/21, 1488/4096 cellules historiques occupées TRAIN et 199/731 mots DEV absents TRAIN. LOOKUP NLL1,904824 contre LOCK50 0,692632, DIFF50 0,692489, LAST0,691471. Le lissage retire une grande part de mauvaise calibration du dictionnaire rare, mais BA reste inférieure à LAST : LOOKUP48,412 %, LOCK50 53,044 %, DIFF50 51,331 % contre LAST57,362. LOCK50 perd 25 bonnes réponses nettes, borne −8,124 pp. REV-LOCK50 53,770 % est encore légèrement meilleur, aucun avantage de l'ordre original établi. DIFF50 en 2017 atteint 55,262 vs46,597, +46 nettes et borne +3,283 pp, mais échoue au transport. Le LAST 2016/2018 est inversé par rapport à des cohortes à amorce courte, tous les témoins sont appariés ici; pas de comparaison CUT/TWIN gelés. Pas de nouveau mélange ni retune. Aucune promotion; données Bitstamp déjà disponibles pour recherche non commerciale, aucune réserve ni prévision par cas publiée. Rejouer `node run.js prefix.csv` (lignes1–3654).