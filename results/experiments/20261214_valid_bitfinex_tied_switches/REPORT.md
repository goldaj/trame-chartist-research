# VALID — À la milliseconde, ignorer les groupes mixtes change rarement la frontière

282 fenêtres Bitfinex BTC/USD vérifiées, sans cible. Pour chaque seuil, calculer la première clôture certaine sur tous les ordres dans un groupe, puis comparer au même flux limité aux groupes de signe pur.

| Résolution | Seuil | Clôtures certaines | Possible plus tôt que certaine | Tri arbitraire anticipe | Témoin pur plus tard / jamais |
|---|---:|---:|---:|---:|---:|
| 1 ms | 3 | 282 | 2 | 1 | 1 / 0 |
| 1 ms | 10 | 280 | 3 | 0 | 4 / 0 |
| 100 ms simulés | 3 | 282 | 15 | 6 | 15 / 0 |
| 100 ms simulés | 10 | 280 | 42 | 19 | 41 / 1 |

À la résolution originale, l'enveloppe ne change le moment du témoin simple que sur **1/282** ou **4/280** clôtures. Le regroupement simulé rend l'incertitude visible, mais ne prouve aucun délai réel de réception. Garder la version exacte pour qualifier une source agrégée, pas comme nouveau signal à ajuster sur cette faible différence. Aucun score, aucune source privée ou issue de prix par fenêtre publiée. Gel `8c6a6f02b640cb5eb86bd5ab8ec7b5d900778de4`, rejeu `python run.py CACHE_BITFINEX_GELÉ`.
