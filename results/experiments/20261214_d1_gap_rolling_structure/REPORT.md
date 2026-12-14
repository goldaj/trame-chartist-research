# J+1 · Stabilité des fréquences confirmée, identité des fronts non conservée

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur 366 puis 364 jours appariés, **sans lire les réponses** :

| Quantification | Fermetures / activations 2020 | Fermetures / activations 2021 | Jaccard exact des fronts contre fixe, 2020 / 2021 |
|---|---:|---:|---:|
| Seuils TRAIN fixes | 76 / 344 (22,09 %) | 41 / 357 (11,48 %) | référence |
| Rang causal 24 h | 74 / 353 (20,96 %) | 65 / 347 (18,73 %) | 26,61 % / 33,78 % |
| Rang causal 168 h | 67 / 354 (18,93 %) | 64 / 351 (18,23 %) | 40,63 % / 39,73 % |

Comme [à H+1](../20261214_h1_gap_rolling_structure/REPORT.md), la fréquence est plus stable mais près de 60 % des fronts parmi ceux émis par l’une ou l’autre règle ne coïncident pas en rang exact. Quand ils coïncident, le signe coïncide aussi sur cet échantillon. En régime de choc haut 2021 : 10 / 98 en fixe et 17 / 96 en 168 h ; les petits dénominateurs conseillent de ne pas régler de seuil par régime ici. Les 76 fermetures fixes de 2020, contre 77 dans le pilote, sont liées au seuil estimé sur la cohorte avec historique causal complet. Le rang est une nouvelle représentation, pas un score directionnel. Prochaine vérification : à support égal, témoin de même fréquence et comparaisons de corrections nettes. Rejeu CPU `python check.py DOSSIER_BITSTAMP_M1 TWIN_pre2022.npz` (seuls horodatages du benchmark lus), réserve fermée.