# D1-541 MARGINTHERMOSTAT — les erreurs de confiance ont-elles une grammaire ?

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/marginthermostat_d1.py)

La correction non linéaire croise marge de confiance de TWIN et forme des 16 dernières bougies entièrement disponibles. Les tertiles et la médiane sont propres à chaque TRAIN. Chaque cellule apprend un résidu amorti par un dénominateur n+40 ; le seuil de classification ne change pas. Toutes les cellules sont vues dans chaque pli TRAIN. Un test calculé à la main confirme l'amortissement, un autre que les valeurs futures ne changent pas les seuils passés.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Cellules forme × marge | 52,395 % | 0,249423 |
| Marge seule | 52,830 % | 0,249144 |
| Forme seule | 52,862 % | 0,248564 |
| Cellules sur forme plus ancienne | 51,692 % | 0,249612 |
| Ridge | 54,258 % | 0,247707 |
| TWIN | 54,521 % | 0,247736 |

Face à TWIN, −2,126 points, IC mensuel 95 % [−4,013 ; −0,307]. Le non-linéaire modifie 361 décisions par rapport à TWIN et 275 par rapport au témoin à forme plus ancienne. Il n'améliore ni la direction ni les probabilités. Ridge change 51 décisions, reste sous TWIN pour la direction, et son Brier nominalement meilleur ne valide pas cette table. Deux replays exacts, aucune réserve.
