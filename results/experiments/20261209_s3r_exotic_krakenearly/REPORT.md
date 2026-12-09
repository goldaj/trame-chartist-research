# H1-862 · KRAKENEARLY

La [route publique Kraken XBT/USD](https://docs.kraken.com/api-reference/market-data/get-recent-trades) a fourni des transactions aux dates anciennes demandées et dépassé la fin des trois fenêtres. Mais sur ces **six heures prédéclarées**, Kraken compte **26 minutes avec au moins une transaction** contre **209 minutes à volume positif chez Bitstamp**. Aucune des heures Kraken n’atteint 30 minutes négociées (maximum observé : 18) ; trois des six les atteignent chez Bitstamp. Rien ne permet d'étendre ce constat à toutes les séances.

| Fenêtre de 00:00 à 02:00 UTC | Minutes Kraken (deux heures) | Minutes Bitstamp |
|---|---:|---:|
| 3 déc. 2013 | 0 + 3 | 51 + 47 |
| 11 juin 2014 | 0 + 0 | 21 + 25 |
| 12 oct. 2016 | 5 + 18 | 29 + 36 |

Trois appels publics, un par date. Aucun accès à l'archive complète ni à la réserve 2022–26. Les zéros signifient que le flux REST renvoyé n’a enregistré aucune transaction de la fenêtre correspondante, pas qu’on doit fabriquer des prix ni attribuer l’absence à une panne. La complétude commerciale de la source ne se déduit pas de ces trois pages. Le lancement public de [Kraken en septembre 2013](https://blog.kraken.com/news/kraken-opens-for-trading) exclut cette place comme solution au manque de données de 2012. Ne pas dupliquer ces heures dans la validation et ne pas extrapoler à partir d'une seule place.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/krakenearly_h1_862.py). Deux lectures identiques des agrégats sur réponses mises en cache et conservées en privé. Pas de prix ni de labels de prévision traités, aucun fit, aucun ordre.
```sh
python research/token_grammar/krakenearly_h1_862.py private_requests replay local_krakenearly.json
```
