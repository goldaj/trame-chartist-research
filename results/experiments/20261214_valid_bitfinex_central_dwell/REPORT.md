# VALID — Le séjour central change la couverture, pas l’heure des clôtures communes

Sur 279 fenêtres Bitfinex BTC/USD, 274 ont un ancrage valide. Chaque lettre résume un prix de fin de minute, avec tous les prix possibles à timestamp identique. Un trou n'est jamais rempli.

| Bande | Séjour : possible / certain | Histogramme : possible / certain | Témoin seul certain |
|---|---:|---:|---:|
| ±5 pb | 52 / 35 | 56 / 38 | 3 (0 / 1 / 2 par année) |
| ±10 pb | 23 / 15 | 26 / 18 | 3 (1 / 0 / 2) |

Quand les deux règles certifient une clôture, leurs premiers instants certains sont toujours identiques. Ici la contiguïté élimine quelques cas, mais ne donne pas une frontière différente sur le support commun. Rien ne dit que les trois cas éliminés aident ou nuisent à la prévision. Il faudrait démontrer un effet de sélection sur des dates distinctes avant de remplacer le témoin. Aucune cible, aucun ajustement, pas de réutilisation des ticks comme durée ni d'heure historique de réception présumée.

Gel `5af7a608afc1918ded502b477c468a8b823edd7b`, rejeu `python run.py CACHE_BITFINEX_GELÉ`.
