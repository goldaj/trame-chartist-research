# H+1 — La bougie minute ne transporte pas intégralement le mot des quanta

Sur les **mêmes 300 fenêtres Bitfinex**, l’agrégation à la minute fait perdre **67/145** clôtures à 0,1 BTC et **30/120** à 1 BTC. Parmi les mots encore observés aux deux résolutions, **7/78** et **12/90** changent même de sens. Les rangs atteints dans la même minute ne permettent pas de connaître lequel des côtés a franchi le seuil d'abord ; on ne les ordonne pas après coup.

| Unité | Bitfinex ms → minute | Binance minute, 720 fenêtres | Binance à contre-sens du volume net |
|---|---:|---:|---:|
| 0,1 BTC | 145 → 78 | 0 | 0 |
| 1 BTC | 120 → 90 | 109 | 21 |
| 10 BTC (sensibilité) | 22 → 17 | 229 | 20 |

Sur Binance, 14 326/14 400 rangs à 0,1 BTC passent dans la même minute pour les deux côtés : **zéro émission n’est pas preuve de zéro inversion** dans les transactions. Le bras 1 BTC établit une couverture minute au moins partielle, mais Binance BTC/USDT et Bitfinex BTC/USD ne sont pas un même instrument ni deux périodes indépendantes. La hausse de couverture à 10 BTC n’est pas un gain prédictif ; ne pas choisir l’unité sur ce seul résultat. Pour tester la variante fine, il faut une archive d’exécutions ; pour la variante minute, qualifier séparément son phénomène et son témoin de volume. Aucune cible ni réception historique consultée.

Gel `25cf618723a4d22e99a584cc56abc56a94f56b7c`. Rejeu `python run.py POINT_402_PRIVÉ.zip BTCUSDT-1m-2021-11.zip`. Empreintes contrôlées et aucune donnée par cas publiée.
