# J+1 — DVOL sur l’été 2021 : effet ponctuel, sans réplication
Précontrôle UTC réussi. TRAIN identique (85 journées), test de transport distinct (48 journées : 20 en juillet, 21 en août, 7 en septembre, 13 blocs). Sur les mêmes jours :

| Bras | Direction équilibrée | Brier | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| TWIN | 51,43 % | 0,24519 | 0 / 0 |
| Spot centré | 42,14 % | 0,24999 | 1 / 5 |
| DVOL seul, centré | 53,21 % | 0,24388 | 2 / 1 |
| Spot + DVOL, centré | 52,50 % | 0,24879 | 3 / 2 |
| Spot + DVOL retardé, centré | 44,64 % | 0,24879 | 2 / 5 |
| Ajustement global seul, moitié, sans DVOL | 55,71 % | 0,25103 | 6 / 6 |

Le résultat DVOL seul correspond à un gain de **1,79 point** avec intervalle descriptif de **−3,85 à +6,90 points** contre TWIN. Il était sous TWIN sur le lot distinct d'octobre–novembre. Cette fois, la fusion complète retombe à une seule prédiction de hausse en 48 jours, comme la version complète de l'automne qui n'en donnait aucune. Le niveau d'ajustement à lui seul peut faire mieux sur le sens local sans améliorer la probabilité. Pas de sélection de bras avant un autre lot et pas de confirmation à 60 %. Aucun accès à la réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Tous les bras](results.json).
