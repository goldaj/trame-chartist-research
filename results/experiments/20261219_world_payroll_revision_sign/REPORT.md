# Créations d’emplois US : les révisions changent l’ampleur, pas le signe dans ces trois cas
[Protocole](PROTOCOL.md). Emplois non agricoles désaisonnalisés, milliers ; chaque ligne contient les premiers chiffres, pas les séries finales. La comparaison porte sur la **variation des créations mensuelles**, pas le changement du taux de chômage.

| Publication nominale UTC | Créations du mois, première lecture | Mois précédent révisé ce jour / publié la première fois | Variation comparée au révisé / à l’initial |
|---|---:|---:|---:|
| [8 oct. 2021, 12 h 30](https://www.bls.gov/news.release/archives/empsit_10082021.htm) | +194 | +366 / +235 | −172 / −41 |
| [5 nov. 2021, 12 h 30](https://www.bls.gov/news.release/archives/empsit_11052021.htm) | +531 | +312 / +194 | +219 / +337 |
| [3 déc. 2021, 13 h 30](https://www.bls.gov/news.release/archives/empsit_12032021.htm) | +210 | +546 / +531 | −336 / −321 |

Les signes ne changent pas ici ; l'écart de magnitude atteint **131 000**. En mars ou novembre, une jointure à heure UTC fixe serait risquée : le 5 novembre 2021 était encore en EDT alors que le 3 décembre était en EST. Conserver « nouvelle valeur » et « révision précédente » séparées et n'utiliser ni la version finale ni un pseudo-consensus. Ces chiffres sont issus de l’enquête d’établissements ; le taux de chômage vient d’une autre enquête et ne lui sert pas de substitut. Heures d'embargo et versions, pas de preuve de réception effective, aucun BTC, score ou réserve ouverte.