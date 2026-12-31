# H+1 — Volume associé aux continuations ou aux retournements

[Protocole](PROTOCOL.md) fixé au commit `e413f4dbbe1d383e391e627de1dfe76b3a570d3f` avant calcul. [Code](replay.py) · [Agrégats](metrics.json). 160/160 agrégats parents complets exacts, 12 nouveaux scores, 172 évaluations/rejeux. 16 fichiers SHA contrôlés, 364 contrôles de préfixe, 6561 fixtures et 3934/4222/3194 distinctions de codes sous rotation, deux reprises identiques (22,217/21,640 s sur un thread). SHA-256 JSON complet `256f52d27d79ef1e3125e8367755c2c4a13a556ea07ee1190b160b7ab37e6338`. Conservé dans les agrégats publics : résultats parent BA et métriques complètes nouveaux bras. Aucun accès réserve.

| Fenêtre | Code | BA % | Borne absolue % | R/D vs LAST | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ rotation pp | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | TURN-VOL-CONT | 54,954 | 52,848 | 0/0 | 0,000 | -0,632 | 0,000 | 1335/1335 | 54,954 |
| 2019AugSep | TURN-VOL-CONT-ROT | 54,954 | 52,848 | 0/0 | 0,000 | -0,632 | 0,000 | 1335/1335 | 54,954 |
| 2019AugSep | TURN-VOL-REV | 54,954 | 52,848 | 0/0 | 0,000 | -0,632 | 0,000 | 1335/1335 | 54,954 |
| 2019AugSep | TURN-VOL-REV-ROT | 54,954 | 52,848 | 0/0 | 0,000 | -0,632 | 0,000 | 1335/1335 | 55,847 |
| 2019AugSep | TURN-VOL-GAP | 54,962 | 52,835 | 10/9 | -0,452 | -0,906 | -0,452 | 1335/1335 | 55,197 |
| 2019AugSep | TURN-VOL-GAP-ROT | 54,954 | 52,848 | 0/0 | 0,000 | -0,632 | -0,436 | 1335/1335 | 55,825 |
| 2019NovDec | TURN-VOL-CONT | 57,019 | 54,691 | 0/0 | 0,000 | -0,157 | 0,000 | 1335/1335 | 57,147 |
| 2019NovDec | TURN-VOL-CONT-ROT | 57,019 | 54,691 | 0/0 | 0,000 | -0,157 | 0,000 | 1335/1335 | 57,074 |
| 2019NovDec | TURN-VOL-REV | 57,019 | 54,691 | 0/0 | 0,000 | -0,157 | 0,000 | 1335/1335 | 57,019 |
| 2019NovDec | TURN-VOL-REV-ROT | 57,019 | 54,691 | 0/0 | 0,000 | -0,157 | 0,000 | 1335/1335 | 57,019 |
| 2019NovDec | TURN-VOL-GAP | 56,844 | 54,520 | 9/11 | -0,635 | -0,650 | -0,635 | 1335/1335 | 57,119 |
| 2019NovDec | TURN-VOL-GAP-ROT | 57,019 | 54,691 | 0/0 | 0,000 | -0,157 | -0,279 | 1335/1335 | 57,019 |

## Lecture

- CONT et REV (réels et rotations) exactement LAST sur les deux fenêtres. Même après distinction des codes synthétiques, aucune nouvelle décision. Tous les supports doubles 1335/1335 : ce n'est pas une pénurie de cellules admissibles.
- GAP seul modifie les décisions : août–septembre 54,962 % vs LAST 54,954 et COUNT 55,268 %, 10 réparations classe0/9 dégradations classe1, borne relative −0,452 pp contre LAST. Novembre–décembre 56,844 % vs LAST 57,019 et COUNT 57,022 %, 9 corrections classe0/11 dégradations classe1, bornes −0,635/−0,650 pp. Rotation exactement LAST ; pas de gain stable. Le maximum du plafond double 57,147 % pour CONT récent, qui joue exactement LAST. 10/12 alias, aucune borne positive vs LAST ou COUNT, aucun score ou plafond ≥60 %. Cette décomposition du volume par type de transition n'apporte donc pas de correction de direction exploitable dans ce cadre. Pas de promotion, pas d'ajustement de seuil sur ces dates.
