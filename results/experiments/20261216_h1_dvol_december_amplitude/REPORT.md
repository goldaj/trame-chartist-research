# H+1 — Décembre DVOL : deux tokens de plus, mais des probabilités moins justes

Sur **97 heures** du 19 au 23 décembre 2021, TRAIN inchangé (2 086 cas finissant avant juillet), le calcul « prédire, noter, apprendre » ne confirme pas l'apport DVOL.

| Bras en ligne | Tokens exacts | Brier ordinal (bas = mieux) |
|---|---:|---:|
| Spot | 29/97 (29,90 %) | 0,210932 |
| Spot + DVOL | 31/97 (31,96 %) | 0,212673 |
| Spot + DVOL retardé | 33/97 (34,02 %) | 0,212162 |

La fusion figée fait aussi 31/97 et un Brier légèrement meilleur que sa version en ligne (0,212548). Le bras spot figé obtient le meilleur Brier (0,210752). Les écarts ne prouvent rien sur deux blocs calendaires. La décision directionnelle CUT n’est pas changée. Son score local élevé (60,76 % sur ces 97 h) n’est ni un gain de grammaire ni une confirmation à 60 % : il ne remplace pas CUT à 55,714 % sur 43 800 h. Aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Rectification du périmètre avant scores](ERRATUM_SUPPORT.md) · [Code](check.py) · [Résultats](results.json).
