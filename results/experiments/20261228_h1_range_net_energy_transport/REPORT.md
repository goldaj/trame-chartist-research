# H+1 · Transposition de l'énergie range/net J+1

[Protocole](PROTOCOL.md) 3486afd67613b575eed6c4ba24f7d873652a56c3. 16 SHA, 4 096 fixtures ×10 avec erreur maximale nulle sur cet alphabet, 8 721 TRAIN et 1 425 + 1 425 DEV. 14 évaluations.

| Bras | Août–sept. 2019 BA | Nov.–déc. 2019 BA |
|---|---:|---:|
| LAST | 54.965 % | 56.995 % |
| RANGE | 54.965 % | 56.995 % |
| NET | 54.965 % | 56.995 % |
| RATIO | 54.965 % | 56.995 % |
| JOINT | 54.965 % | 56.995 % |
| LAG-RATIO | 54.965 % | 56.995 % |
| RELATIVE | 54.965 % | 56.995 % |

**Toutes les décisions sont exactement celles de LAST** : 0 changement sur les 2 850 origines pour les six variantes. Cela ne signifie pas que les codes soient égaux : états RANGE/NET discordants sur 275 puis 222 cas. La différence de probabilités n'entraîne pas de changement de côté du seuil dans ce fit. NLL non nécessairement égales, agrégats disponibles. Le contrôle de continuité exclut les origines au démarrage ou aux ruptures de l'archive, donc support différent du lot EDGE, et référence CUT gelée non appariée. Le petit avantage descriptif RELATIVE quotidien ne se transporte pas à l'heure. Pas de promotion, pas de 60 %, réserve fermée. Écarter cette famille de nouveaux balayages de seuil.

[Code](run.py) · [Agrégats](metrics.json)
