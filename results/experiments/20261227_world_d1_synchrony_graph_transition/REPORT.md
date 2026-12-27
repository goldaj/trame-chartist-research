# Syntaxe temporelle des transitions de graphe monde

Protocole avant fit 89ded6189581866197abd1f8b9e756d0ba499825. 16 384 fixtures exactes (paires de graphes × sommet), 16 SHA, deux replays identiques et 64 ajustements. Les gains/pertes incidents vérifient gain−perte=variation du degré ; churn peut distinguer les substitutions dont le degré reste égal. 354/719 TRAIN et origines test communes à tous les bras.

| Cible | Fenêtre | N | Changement d'arête | Changement degré nul | LAST | COUNT | DEGREE | EDGE-TRANSITION | LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 365 | 77 | 2 | 51,005 % | 51,968 % | 50,406 % | 51,304 % | 51,471 % |
| ETH | 2019–2019 | 365 | 61 | 2 | 56,510 % | 53,396 % | 55,610 % | 54,981 % | 56,265 % |
| XRP | 2019–2019 | 365 | 81 | 3 | 58,100 % | 56,689 % | 57,474 % | 56,569 % | 58,062 % |
| LTC | 2019–2019 | 365 | 68 | 0 | 53,709 % | 53,724 % | 54,662 % | 51,306 % | 52,643 % |
| BTC | 2020–2021 | 731 | 148 | 4 | 57,362 % | 59,011 % | 55,134 % | 57,150 % | 56,498 % |
| ETH | 2020–2021 | 731 | 118 | 2 | 55,271 % | 55,506 % | 54,608 % | 54,828 % | 55,285 % |
| XRP | 2020–2021 | 731 | 145 | 3 | 56,684 % | 57,538 % | 55,536 % | 56,890 % | 56,554 % |
| LTC | 2020–2021 | 731 | 146 | 1 | 53,245 % | 51,533 % | 51,778 % | 53,748 % | 53,476 % |

BTC 2020/21 : 148 origines changement d'arête, 4 seulement substitution sans variation de degré, 261/731 transitions discordantes du témoin retard. EDGE-TRANSITION 57,150 % vs LAST 57,362 %, COUNT 59,011 %, borne −3,874 pp vs COUNT. Le transport vers la grammaire des transitions ne corrige donc pas l'échec du graphe statique. LTC NET et CHURN nominalement supérieurs à COUNT (bornes +0,605 et +0,640 pp) mais non à LAST ni au lag, et pas de transport en 2019. Pas de preuve de gain. Identité algébrique des caractéristiques ≠ prévisibilité. Pas de validation indépendante, TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
