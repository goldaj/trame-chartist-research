# J+1 · Masques de modification appariés

[Protocole](PROTOCOL.md) fixé à `9b329b14ca4ced07fb30b0bce4e0a2d9f34eb035`; [code](check.js), [agrégats](metrics.json). 78/78 résultats du parent exacts, 2388 rotations rétrospectives (199×2 bras×6 fenêtres), zéro nouveau fit, 12/12 groupes de 199 masques distincts. Deux exécutions 3,692/3,618s égales, FNV `11af2b1939409bd1`. Toutes rotations conservent effectif de désaccords dans chaque groupe bloc30/décision LAST.

| Période | Bras | Réel BA % | LAST % | Médiane nulle % | Q95 % | Témoins ≥ réel /199 | ≥60 |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015–2015 | RUN-MASS | 45.936 | 44.059 | 44.839 | 47.581 | 66 | 0 |
| 2015–2015 | RUN-LENGTH | 46.448 | 44.059 | 49.190 | 53.578 | 177 | 0 |
| 2016–2016 | RUN-MASS | 46.126 | 46.932 | 46.685 | 47.802 | 179 | 0 |
| 2016–2016 | RUN-LENGTH | 46.099 | 46.932 | 50.568 | 55.037 | 196 | 0 |
| 2017–2017 | RUN-MASS | 48.087 | 53.403 | 51.496 | 55.474 | 176 | 1 |
| 2017–2017 | RUN-LENGTH | 47.223 | 53.403 | 51.200 | 54.610 | 197 | 0 |
| 2018–2018 | RUN-MASS | 55.384 | 55.632 | 55.932 | 57.576 | 152 | 0 |
| 2018–2018 | RUN-LENGTH | 49.824 | 55.632 | 53.661 | 58.046 | 191 | 2 |
| 2019–2019 | RUN-MASS | 50.406 | 48.995 | 47.663 | 50.406 | 14 | 0 |
| 2019–2019 | RUN-LENGTH | 49.794 | 48.995 | 49.246 | 55.279 | 96 | 1 |
| 2020–2021 | RUN-MASS | 57.797 | 57.362 | 57.521 | 58.900 | 82 | 0 |
| 2020–2021 | RUN-LENGTH | 53.191 | 57.362 | 51.812 | 54.569 | 44 | 0 |

**Masse récente : 57,797%, 32 décisions changées, 82/199 témoins atteignent ou dépassent, médiane57,521, Q95 58,900.** L'écart au témoin simple LAST57,362 ne démontre pas des dates de correction spéciales. En 2019, 14/199 atteignent50,406, mais score absolu faible. Aucune des 12 configurations ne dépasse strictement le Q95, quatre rotations atteignent 60% alors que les deux bras réels n'y arrivent jamais. Ce sont des contrôles conditionnels descriptifs (le masque réel est connu), pas des probabilités de significativité corrigées ni des modèles tradables. Ne pas augmenter le nombre de variantes numériques de cette famille; chercher information de localisation temporelle. Réserve fermée.
