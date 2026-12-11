# BitMEX H+1 : la prime confirmée par l’intérêt ouvert ne bat pas CUT

[Pilote figé sans ajustement](PROTOCOL.md), **126 heures appariées sur six jours**. Les trois valeurs doivent chacune avoir varié récemment ; aucune observation au-delà de l'origine. Vérification des 43 800 étiquettes CUT sur les clôtures Bitstamp. Le vote ne cherche pas à identifier qui est long ou court.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 58,77 % | 0 / 0 |
| Prime et intérêt ouvert | 54,45 % | 13 / 20 |
| Prime seule | 53,87 % | 25 / 34 |
| Prime et intérêt ouvert retardés | 53,71 % | 14 / 22 |
| Index et intérêt ouvert | 51,99 % | 22 / 30 |

La combinaison améliore marginalement les témoins, pas le repère (−4,31 points). La différence reste négative dans cinq des six suppressions d'une journée ; retirer juin 2020 la fait passer à +0,54 point, signe que le lot est fragile. Pas de preuve de gain, ne pas adapter les règles sur ces six jours. La référence complète reste **55,71 %**. Aucune réserve ni opération réelle.

Rejeu `PYTHONPATH=. python results/experiments/20261211_h1_bitmex_oi_pilot/run.py cache-19-21 cache-20`. [Sources](../20261211_h1_bitmex_2020_ticker_panel/REPORT.md), [empreintes et résultats agrégés](results.json), sans observations par cas.
