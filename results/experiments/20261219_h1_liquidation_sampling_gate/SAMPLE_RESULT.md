# Deux jours de liquidations Binance : rupture observée, pas de test directionnel

[Protocole](REPORT.md) · [Premier téléchargement infructueux](TRANSPORT.md) · [Code](replay.py). La reprise unique des deux URL exactes a renvoyé HTTP 200 ; gzip complets, puis deux exécutions identiques en moins de 1 s ensemble.

| BTCUSDT USDⓈ-M, UTC | Lignes BTCUSDT (tous symboles) | Secondes de place avec >1 message | Maximum par seconde de place | Heures avec ≥1 message reçu | Latence médiane / p95 |
|---|---:|---:|---:|---:|---:|
| 1 avril 2021 | 4 761 (67 205) | 588 | 104 | 24/24 | 112 / 904 ms |
| 1 septembre 2021 | 1 461 (24 135) | 0 | 1 | 24/24 | 15 / 302 ms |

Aucune ligne BTCUSDT hors jour UTC, aucun doublon exact, aucune réception antérieure à l’horodatage de place et aucun changement de compte brut horaire lorsqu’on joint par l’une ou l’autre horloge sur ces **deux** jours. Maxima entre messages reçus consécutifs : 34,75 et 38,08 min ; 24/24 heures non vides ne prouvent pas que la connexion a été continue. Ce n’est pas une estimation du nombre de liquidations manquées, de leur taille ni d’un effet de marché. L’observation de septembre est compatible avec le changement de flux documenté ; les deux jours isolés ne mesurent pas l’évolution de l’activité réelle. Conserver l’horloge de réception du collecteur. Aucun prix redistribué, aucune prévision, réserve non utilisée.

Rejeu, archives nommées `04.gz` et `09.gz` : `python replay.py <dossier>`.
- Avril : `2f43f91b5e3736e599db4293d145a9dd8dac9233cd1545b7218dbdebed576f29`
- Septembre : `beb20c4428bcf50941781df3e8b3b77f6bd897ca3e83ec6c688341819690c6f1`
