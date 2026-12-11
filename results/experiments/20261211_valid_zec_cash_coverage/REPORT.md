# VALID · Évaluation de direction et exposition ne sont pas interchangeables

Audit du témoin EMA **générique** des deux pilotes ZEC J+1. En requalifiant les appels « baisse » en « rester en cash », on ne prédit plus les deux classes. On mesure alors la couverture, pas une précision équilibrée comparable.

| Cohorte | Précision équilibrée binaire | Exposition en lecture long/cash | Couverture des hausses | Couverture des baisses |
|---|---:|---:|---:|---:|
| [2020, 137 j](../20261211_d1_zec_2020_replication/REPORT.md) | 50,00 % | **100,00 %** | 100,00 % | 100,00 % |
| [2021, 77 j](../20261211_d1_zec_transfer_first_pass/REPORT.md) | 43,69 % | **31,17 %** | 26,09 % | 38,71 % |

En 2020 le signe EMA appelle **toujours la hausse** : c'est un témoin constant, pas une EMA qui discrimine la direction sur cet échantillon. En 2021 seuls 24 jours sur 77 sont exposés dans la lecture long/cash, dont 12 jours de hausse. Aucun résultat de performance économique, de frais, d'ordres ni de reproduction du bot. Les futurs comparatifs doivent conserver côte à côte binaire, couverture par classe et abstention ; un PnL simulé relève d’un exercice séparé.

[Protocole](PROTOCOL.md) · [Code](coverage.py) · [Agrégats](metrics.json). Deux passages identiques et scores binaires conformes aux pilotes.
