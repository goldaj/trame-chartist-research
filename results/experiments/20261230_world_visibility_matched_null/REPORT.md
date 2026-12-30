# WORLD D1 · Null conditionnel de visibilité relative

**Diagnostic, pas une nouvelle stratégie.** Le résultat XRP 2019 RES-VIS dépasse effectivement le quantile 95 % descriptif des plafonds et du score gelé dans son null conditionnel ; néanmoins d'autres bras et des labels tournés dépassent aussi les seuils. Ce contrôle est postérieur au repérage du candidat, non confirmatoire, et il ne transporte pas vers 2020–21 ni BTC.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_world_relative_return_visibility/REPORT.md). Préenregistrement `e744ae9c82f049a79e5e2e22896969816f8d498f` avant **ce** calcul ; 88/88 BA et supports/plafonds présents exactement reproduits, 64 plafonds réels, 12 736 rotations (chacune avec deux agrégats, une seule simulation de labels), total 12 888 diagnostics/rejeux. 16 SHA, calendrier UTC exact, 6 561 fixtures, 188 préfixes ; deux exécutions identiques (6,075/5,811 s, SHA-256 `2b008019893ac6a2cfae193fceaee81a23c90e9ff896b789d84d5b0637cda1ef`, 1 CPU).

## Candidat auxiliaire XRP

| RES-VIS | BA gelée réelle | Q95 gelée | ≥ réelle | Plafond réel | Q95 plafond | ≥ réel |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | 61,161 % | 59,510 % | 2/199 | 61,161 % | 60,060 % | 3/199 |
| 2020–21 | 53,088 % | 55,558 % | 110/199 | 56,684 % | 57,133 % | 199/199 |

En 2019, 15/199 plafonds tournés et 8/199 scores gelés atteignent 60 %. Plafond maximal du null 62,262 %. Le vrai résultat n'avait pas de borne absolue ≥60 (58,129 %) ni de gain à borne positive vs LAST/COUNT. Les rotations sont conditionnées sur LAST et soutien, pas un p-valeur calibrée : le candidat était repéré **avant ce diagnostic**, après observation du score. Pas de correction de multiplicité ni preuve de régime futur. La perte de transport demeure décisive.

## BTC récent (2020–21)

| Bras | Plafond réel % | Q95 plafond | ≥ réel | BA gelée % | Q95 gelée | ≥ réelle |
|---|---:|---:|---:|---:|---:|---:|
| OWN-VIS | 57,362 | 57,766 | 199/199 | 54,732 | 57,214 | 163/199 |
| PEER-VIS | 57,362 | 57,487 | 199/199 | 55,557 | 57,487 | 107/199 |
| DIFF-VIS | 57,362 | 58,088 | 199/199 | 57,362 | 57,362 | 199/199 |
| RES-VIS | 58,076 | 58,223 | 15/199 | 56,731 | 57,834 | 41/199 |
| JOINT-VIS | 57,362 | 57,935 | 199/199 | 57,362 | 57,362 | 199/199 |
| EDGE-DIFF | 57,362 | 58,385 | 199/199 | 54,234 | 57,267 | 195/199 |
| VIS-ROT | 57,362 | 57,570 | 199/199 | 57,362 | 57,362 | 199/199 |
| VIS-LAG7 | 57,362 | 58,728 | 199/199 | 56,664 | 57,491 | 35/199 |

Sept plafonds = LAST, 199/199 rotations ≥ réel chacun, RES-VIS seul 58,076 %, 15/199 ≥ réel et sous Q95 58,223 %. Son score gelé 56,731 % est inférieur à 57,834 % de Q95. Aucun score ou plafond tourné à 60 % pour BTC récent. En 2019, le plafond VIS-LAG7 dépasse Q95, 0/199 ≥ réel, mais c'est le témoin temporel retardé.

## Multiplicité observée sur le menu

| Actif/fenêtre | Plafonds tournés ≥60 | Scores gelés tournés ≥60 |
|---|---:|---:|
| BTC 2019 | 2 | 0 |
| BTC 2020–21 | 0 | 0 |
| ETH 2019 | 22 | 1 |
| ETH 2020–21 | 3 | 1 |
| XRP 2019 | 66 | 15 |
| XRP 2020–21 | 1 | 0 |
| LTC 2019 | 4 | 0 |
| LTC 2020–21 | 0 | 0 |

Sur 12 736 rotations, 98 plafonds et 17 scores gelés atteignent 60 %, dont 2 plafonds et zéro score gelé pour BTC toutes fenêtres. Maximum plafond tourné BTC 60,763 %. Trois plafonds réels >Q95 (BTC2019 VIS-LAG7, XRP2019 PEER-VIS/RES-VIS) ; cinq scores gelés réels >Q95 (BTC2019 EDGE-DIFF, ETH2020 PEER-VIS, XRP2019 RES-VIS, LTC2019 OWN-VIS/PEER-VIS). Aucun nouveau modèle ni réajustement. Le contrôle conserve marges LAST et soutien, non la dynamique temporelle globale ; ce sont des fréquences descriptives, pas des probabilités d'erreur confirmatoires. Réserve fermée.
