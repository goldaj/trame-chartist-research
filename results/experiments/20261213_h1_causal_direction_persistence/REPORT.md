# H+1 — Comme à J+1, l’erreur précédente ne donne pas une bonne règle de correction

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

| Règle, mêmes 43 796 heures | BA direction BTC | BA transition vs persistance |
|---|---:|---:|
| CUT | **55,717 %** | 53,400 % |
| Répéter le dernier sens | 45,791 % | 50,000 % |
| Répéter après erreur CUT précédente | 49,437 % | 50,435 % |
| Répéter avec marge ≤1 point | 55,532 % | **53,680 %** |
| Répéter le sens vieux de deux heures | 47,772 % | 47,448 % |
| Même retard, sur erreur connue de cette heure | 51,631 % | 50,016 % |
| Même retard, avec marge ≤1 point | 55,456 % | 53,068 % |

Le modèle repère **81,23 % des inversions**, mais ne trouve que **25,57 % des continuations**, et son score équilibré sur le sens reste 55,72 %. La petite marge améliore le point estimé sur la tâche *transition*, mais pas le sens. Le changement après erreur répare 7 336 prédictions et en dégrade 10 077 ; écart **−6,280 points**, IC apparié par blocs **[−6,862 ; −5,691]**, négatif aussi dans les deux périodes 2017–19 / 2020–21. Aucune variante n’améliore le repère sur le sens.

L’oracle choisissant entre les deux bras après lecture de la vérité atteint **89,811 %** sur ce lot (34 210 désaccords) : les occasions de correction existent, les règles testées ne savent pas les choisir. Ce plafond ne justifie pas de calibrer après coup ; le [constat J+1](../20261213_d1_causal_direction_persistence/REPORT.md) porte sur les mêmes années. Quatre origines retirées faute de deux clôtures précédentes contiguës, dont les deux premières ; le trou natif est préservé. Blocs circulaires de 672 heures observées, susceptibles de franchir ce trou. Deux relectures CPU identiques, aucun fit, aucun prix ou cas publié, réserve fermée. Rejouer : `python run.py ARCHIVE_LOCALE_CUT`.
