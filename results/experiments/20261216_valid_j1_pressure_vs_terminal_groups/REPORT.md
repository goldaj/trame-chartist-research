# VALID — L’ordre des extrêmes contredit rarement le déplacement terminal, et son gain ne se répète pas

Rejeu du correcteur J+1 gelé. Sur **731 jours**, le signe du pilote à tolérance 1e-12 égale toujours la lecture par premiers et derniers extrema des mêmes clôtures. Pas de nouvelle information dans le calcul des amplitudes lui-même.

| Groupe observable avant la prévision | 2020 : effectif ; réparations / dégâts contre le correcteur sans pression | 2021 : effectif ; réparations / dégâts |
|---|---:|---:|
| Même signe que le déplacement terminal | 322 ; 9 / 7 | 325 ; 11 / 12 |
| Signe contraire | 44 ; 9 / 3 | 40 ; 2 / 2 |
| Un signe nul | 0 | 0 |

En 2020, environ la moitié du gain de **+2,495 points** sur le correcteur sans pression vient des 44 jours où l’ordre s’oppose au déplacement final (+1,251 point sur le lot complet). L’autre moitié vient du changement de comportement du correcteur même quand les signes concordent (+1,244). En 2021, les jours d’opposition n’apportent que +0,014 point et les jours d’accord −0,348. Le constat 2020 ne suffit donc pas à valider un routeur qui privilégierait le signal lorsqu’il contredit le déplacement. C’est une décomposition descriptive des résultats, pas un effet causal établi du groupe.

[Protocole](PROTOCOL.md) · [Calcul](check.py) · [Agrégats](metrics.json). `python check.py pressure.py parent.py base.py`. Aucun fit nouveau ni réserve ouverte.
