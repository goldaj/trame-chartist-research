# H1 · Une seconde peut-elle certifier deux bascules ?

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-01.zip` avec le CHECKSUM officiel. Sur 1 472 636 exécutions, 86 005 secondes non vides et avec précédent. Le code propage (dernier signe, nombre de changements plafonné à deux) et vérifie par énumération toute transition sur des paquets de longueur 1–7. Les verdicts certains concordent avec l'ordre des IDs contigus.

| Information conservée au sein d’une seconde | Au moins deux certains | Moins de deux certains | Indécidables |
|---|---:|---:|---:|
| Un seul histogramme par seconde | 0 | 8 115 | 77 890 (90.56 %) |
| Histogrammes milliseconde ordonnés | 71 347 | 14 621 | 37 (0.043 %) |

Parmi les indéterminés de la première représentation, **77 853** deviennent décidables sans reconstruire l’ordre des transactions de même milliseconde. Cette différence ne provient ni du nombre total d'événements ni des heures évaluées, mais de l'ordre que les petits paquets préservent encore. C'est une borne à signe précédent exact par ID, sur une journée, pas un certificat d'heure de réception. Ne pas transférer la proportion à d’autres jours ni confondre reconstruction et direction BTC. Aucun fit, aucune lecture des labels et réserve fermée. SHA-256 `730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145`.