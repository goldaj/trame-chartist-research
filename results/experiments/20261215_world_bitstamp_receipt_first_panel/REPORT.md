# WORLD — Réception Bitstamp : les cours concordent sur 23 heures, pas tous les volumes

Premier échantillon de transactions BTC/USD Bitstamp capturé par [Tardis](https://docs.tardis.dev/historical-data-details/bitstamp), 1er juillet 2019. 48 750 transactions du fichier de réception, sans identifiant répété, inversion de l’ordre de réception ou horloge négative observée. Reconstruction de 23 bougies dont la fin va de 01 h à 23 h UTC, fenêtre de marché semi-ouverte. La barre finissant à minuit est volontairement exclue.

| Contrôle | Résultat |
|---|---:|
| Open, high, low et close exacts contre le panel TRAME | 23/23 |
| Volume exact contre le panel TRAME | 19/23 |
| OHLCV stable dans le collecteur à la clôture, +1 s et +5 s | 23/23 à chaque délai |
| Transactions de la fenêtre enregistrées par ce collecteur après les fins intérieures | 0 |

Quatre heures ont un volume qui ne correspond pas exactement à l’archive, mais ce n’est pas un écart dû aux délais de 0 à 5 s dans ce fichier. Sa cause reste non établie (ne pas supposer une simple précision d’affichage). Une concordance des seuls cours ne suffit donc pas à valider un token qui encode le volume. Ne pas traiter les 23 bougies comme une preuve pour tous les jours ni le timestamp du collecteur comme notre propre heure de réception. La partition est fondée sur sa [réception CSV](https://docs.tardis.dev/downloadable-csv-files), ce qui interdit notamment de généraliser aux frontières entre fichiers. Aucun token par cas ni score BTC n’a été comparé.

**Prochaine vérification :** élargir à des dates préfixées avec davantage d’activité et chercher si les différences de volume persistent avant de rejouer une grammaire qui l’utilise. Pas de redistribution du CSV, de prix ou de volume brut, ni de réserve. [Protocole avant le test](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreinte](metrics.json).
