# H+1 : l’écho ordinal n’est pas rare sur les amplitudes non discrétisées

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| Année UTC de l’origine | Heures couvertes | Échos stricts | Témoin sans écho | Fronts déplacés | Écho oppose somme |
|---|---:|---:|---:|---:|---:|
| 2017 | 8752 | 3605 (41.19 %) | 8744 | 2129 | 1847 |
| 2018 | 8760 | 3578 (40.84 %) | 8760 | 2128 | 1807 |
| 2019 | 8760 | 3542 (40.43 %) | 8760 | 2109 | 1802 |
| 2020 | 8760 | 3527 (40.26 %) | 8760 | 2104 | 1849 |
| 2021 | 8759 | 3657 (41.75 %) | 8759 | 2129 | 1734 |

Les 60 mois ont au moins une émission et une opposition à la somme. L’avance de clôture de certains tokens n’implique pas que la prévision puisse partir plus tôt : l’origine reste fixe, avec une heure de garde. Les agrégats séparent les deux distances observées, 3 et 4 heures entre les fins des triplets. Huit origines 2017 manquent de blocs complets ; un cas frontière du fichier CUT relève d’une origine 2016, hors de ce tableau.

La très faible couverture du test synthétique discret venait en partie des égalités d’amplitude permises dans son alphabet. Le support est non négligeable en données réelles non discrétisées, sans que cela prouve un avantage pour la cible. Comparer ensuite un coefficient fixé sur TRAIN aux sommes et au signe du dernier triplet sur les mêmes frontières, et aux fronts du témoin à distance stratifiée. Aucun label, score ou fit dans ce pilote.
