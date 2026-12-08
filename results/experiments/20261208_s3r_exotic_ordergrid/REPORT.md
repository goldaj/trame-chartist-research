# H1-533 ORDERGRID

Extension de [ORDERWITNESS](../20261208_s3r_exotic_orderwitness/REPORT.md) à la place du repère CUT, Bitstamp BTC/USD, et à la grille 2017–21 complète. La moitié de l'amplitude de l'heure précédente continue à fixer les seuils avant l'heure ; aucun réglage après observation.

- 43 016 des 43 824 heures du calendrier (98,16 %) sont admissibles et réconciliées exactement. 803 divergences OHLC sont exclues, quatre heures sans volume et un précédent invalide. Il ne faut pas corriger le OHLC de référence à partir des minutes.
- 3 927 ouvertes à l'intérieur touchent les deux bornes (9,13 % des heures admissibles). L'ordre devient lisible dans **3 923/3 927 (99,90 %)** : bas d'abord 1 997, haut d'abord 1 926. Quatre ambiguïtés persistent.
- Les clôtures minute seules sont d'accord avec la première touche dans 3 021 des 3 923 cas résolus, en sens opposé dans 815 (20,78 %) et ne touchent aucune borne dans 87 (2,22 %). Une grande majorité des cas ambigus devient donc observable sans confondre extrema et clôtures.

Une archive de tokens a été produite localement, sans aucun prix, pour le prochain test préenregistré sur la cible CUT inchangée. À appliquer après garde d'une heure et contrôle à champ d'ordre perturbé sans changer âge, support ni marges. La réception historique n'est pas attestée. Cet audit ne calcule aucun score et n'extrait aucun label.

[Protocole avant examen](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/ordergrid_h1.py). Deux exécutions donnent les mêmes octets. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/ordergrid_h1.py exotic533/a`, répéter avec `exotic533/b`.
