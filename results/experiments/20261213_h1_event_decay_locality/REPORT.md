# H+1 · Seulement 13 décisions changent là où le jeton diffère

Le bras à intervalles réels (53,558 %) reste sous le bras à intervalles constants (53,615 %) et CUT (53,807 %) sur **8 760 cibles 2021**. Le rejeu reproduit les six comptes publiés. Localisation des différences réel–constant :

| État du jeton | Heures | Réparations / erreurs ajoutées | Delta en points |
|---|---:|---:|---:|
| Présence différente | 289 | 1 / 3 | −0,0225 |
| Présents, signe/âge différent | 1 035 | 5 / 4 | +0,0125 |
| Jeton identique, y compris les deux absents | 7 436 | 11 / 15 | −0,0466 |

Le modèle à intervalles réels déplace **39 décisions** ; seulement **13** accompagnent un changement de jeton. Garder la sortie constante tant que le jeton ne change pas donne **53,605 %** : toujours sous le témoin et CUT. C’est une attribution sur ce lot, pas une règle sélectionnée à rejouer. Comme à J+1, réestimer les variables communes déplace des décisions sans changement de représentation. Aucun champion ni nouveau fit sur MONITOR, réserve fermée, seulement des agrégats. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
