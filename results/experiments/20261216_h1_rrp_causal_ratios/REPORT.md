# H+1 · Les ratios ON RRP ne battent pas CUT

| Précision directionnelle équilibrée sur toutes les heures, repli sur CUT hors support | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Variation ON RRP | 56,613 % | 53,532 % |
| Variation retardée de cinq opérations | 56,647 % | 53,630 % |
| Âge seul | 56,526 % | **53,927 %** |

Sur le support commun, **4 248 heures provenant de 123 opérations** en 2020 et **3 840 heures provenant de 113 opérations** en 2021, la variation est sous CUT : 55,685 vs 56,150 % puis 52,798 vs 53,428 %. Elle fait 177 réparations pour 193 nouvelles erreurs, puis 317 pour 341. Le retardé fait légèrement mieux que le signal courant les deux années ; l’âge seul ne réplique pas son petit avantage de 2021. Les heures ne sont pas autant de publications indépendantes.

La jointure utilise date+1 UTC et exclut six opérations dont la version d’API porte une mise à jour postérieure, y compris si elles affectent le témoin. Les changements de mois et la hausse du taux du 17 juin sont contrôlés, sans hypothèse sur l’heure de publication effective. Aucun résultat confirmatoire, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json), commande `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py nyfed_2019_2021.json`.
