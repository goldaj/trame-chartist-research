# GRAM · L’ordre des retours suffit dans ce test ; ajouter leur profondeur ne change rien

Chaque excursion est découpée dès le retour à l’ancre. On demande quel côté a atteint une profondeur donnée en premier **dans le passé**, malgré la compression du chemin.

| Signature | Profondeur 2 : cas compatibles avec les deux signes, 8 pas | Idem, 10 pas |
|---|---:|---:|
| OHLC et histogramme | 2 / 6 561 | 322 / 59 049 |
| Ajout des excursions sans ordre, avec leur profondeur | 2 / 6 561 | 154 / 59 049 |
| Ajout de l’ordre des excursions, sans profondeur | 0 | 0 |
| Ordre et profondeur, avec ou sans maximum du fragment ouvert | 0 | 0 |

Exemple : les pas `++----++` et leur opposé ont les mêmes sommets, même clôture et mêmes profondeurs d’excursion, mais atteignent +2 ou −2 en premier. Conserver l’ordre sépare ces cas. Sur 10 pas, 50 930 chemins touchent une barrière de profondeur 2 : le témoin OHLC laisse 322 cas ambigus (0,63 % de ce sous-ensemble) et l’inventaire non ordonné en laisse 154. Le résultat est exact dans cette petite fixture unitaire, avec OHLC conservé dans tous les bras ; pas de preuve générale ni d’avantage à conserver les profondeurs en plus de l’ordre. À profondeur 3, le témoin est déjà exact sur ces deux longueurs ; l’extension ne rend pas ce volet discriminant.

Les 65 610 contrôles de suffixe laissent intacts les tokens déjà fermés. Aucune valeur future ne ferme rétroactivement une excursion ; le résumé du fragment ouvert reste provisoire. Avant marché, un nouveau test devrait accroître l’irrégularité des pas plutôt que seulement prolonger la marche unitaire. Pas de score de marché ni de réserve.

[Protocole](PROTOCOL.md) · [Extension](PROTOCOL_EXTENSION.md) · [Code](check.js) (`node check.js 8` ou `node check.js 10`) · [Chiffres](results.json).
