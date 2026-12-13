# J+1 · Le motif robuste ne dépasse ni TWIN ni l’ordre inversé

Même cohorte de **365 jours 2021** (178/187 par classe), apprentissage 2017–20 sur 1 461 origines. Précontrôle UTC sur trois fixtures.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|
| TWIN gelé | **55,698 %** | 0 / 0 |
| Part de hausse | 54,882 % | 13 / 16 |
| Motifs naïfs | 52,997 % | 29 / 39 |
| Motifs robustes | 54,039 % | 14 / 20 |
| Motifs robustes, signes lus à l’envers | 55,390 % | 15 / 16 |

Le motif robuste fait mieux que le motif naïf mais moins bien que la simple proportion des signes. À l'endroit, l'écart vs TWIN est de **−1,66 point** (IC exploratoire par mois : **[−4,68 ; +1,09]**). Le témoin lit uniquement les douze signes déjà disponibles, inversés à l’intérieur de chaque fenêtre ; ne pas en faire une stratégie. Aucune nouvelle confirmation ; ni prix, ni prévisions par origine, ni poids exportés. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).