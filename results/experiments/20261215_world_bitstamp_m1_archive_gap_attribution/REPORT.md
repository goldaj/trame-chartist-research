# WORLD — Les réceptions tardives expliquent tous les écarts M1 de ces trois captures

Périmètre : **4 134 minutes à volume positif** sur 4 140 minutes archivées. Le flux et les fenêtres de marché sont identiques, seule l’heure limite change.

| À partir de la clôture minute | OHLC exacts | Clôtures exactes | Volumes à 1e-8 BTC | Transactions encore non reçues |
|---|---:|---:|---:|---:|
| 0 ms | 4 082 | 4 082 | 4 062 | 80 |
| +25 ms | 4 096 | 4 096 | 4 085 | 51 |
| +50 ms | 4 119 | 4 119 | 4 116 | 18 |
| +100 ms et au-delà | **4 134** | **4 134** | **4 134** | 0 |

Inclure tous les reçus de la capture résout les **52** écarts OHLC (tous impliquent la clôture) et les **72** écarts de volume, sans en créer. Sur cet échantillon, aucun écart résiduel n’impose une autre explication, et le constat [sur les quatre champs du token](../20261215_valid_h1_minute_asof_token_replay/REPORT.md) est cohérent. Il ne faut pas prendre 100 ms pour une latence de transit ou une garantie : il s’agit de deux horloges non étalonnées, de trois journées non aléatoires, des premières 23 h seulement et du point de vue du collecteur. En particulier, ce lot ne fournit pas la symétrie des périodes plus chargées ni un schéma de révisions du fournisseur d’archive.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Aucun prix, volume individuel, score, accès à la réserve ni réemploi dans le bot.
