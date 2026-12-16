# J+1 — Durée et occupation des excursions : aucun ajout ne se répète

Même fenêtre UTC et mêmes 366/365 cibles que le parent ; 201/163 jours avec retour et 1 075 jours d’amorce chronologique. Les bits sont ajoutés séparément au même correcteur par nombre de retours.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par nombre de retours | **59,726 %** | 50,147 % |
| + dernière excursion close ≥3 h | 57,231 % | 51,230 % |
| + ≥12 clôtures dans la zone | 59,489 % | 50,147 % |
| + âge écoulé de l’excursion ouverte ≥3 h | 58,285 % | 50,161 % |

La durée close activait 156/144 origines : ce n'est pas une variable rare, mais son effet s’inverse (−2,495 puis +1,083 points face au compte, chaque intervalle incluant zéro). Le bit « au moins douze clôtures près de l’ouverture » ne s’allume qu’une fois puis jamais ; il est trop peu couvert pour juger l’occupation en général. L'âge de l'excursion ouverte n’améliore pas le parent dans les deux lots. La séparabilité du codage établie sur les fixtures ne suffit donc pas à sortir du plateau.

Précontrôle UTC, empreintes et mutation du label futur réussis ; une excursion ouverte ne fournit que l’âge observé. Rejeu un fil sous verrou D1 : `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
