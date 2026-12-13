# VALID · Le volume hors bande résiste au quadrillage, le compte de minutes moins

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **1 305 209 exécutions, 1 440 minutes**, un jour Binance spot BTC/USDT déjà qualifié. Six maillages gelés, aucun choisi d’après le résultat. SHA du ZIP, ordre strict des IDs, conservation décimale, unité et frontières proches reproduits ; la ligne 10 pb phase 0 vérifie exactement le [premier rapport](../20261212_h1_executed_volume_minute_bridge/REPORT.md).

| Largeur | Phase | Volume réellement hors bande de clôture | Minutes sur plusieurs bandes |
|---|---:|---:|---:|
| 5 pb | 0 | 58,53 % | 1 404/1 440 (97,50 %) |
| 5 pb | ½ | 58,23 % | 1 257/1 440 (87,29 %) |
| 10 pb | 0 | 39,43 % | 1 364/1 440 (94,72 %) |
| 10 pb | ½ | 39,58 % | 832/1 440 (57,78 %) |
| 20 pb | 0 | 26,74 % | 1 330/1 440 (92,36 %) |
| 20 pb | ½ | 18,90 % | 327/1 440 (22,71 %) |

À 10 pb, décaler les frontières d’une demi-bande change de **36,94 points** le taux de minutes multibandes, mais de **0,14 point** la part de volume hors bande. Pour décrire l’information perdue par la bougie, préférer cette part à un indicateur binaire « plusieurs bandes » sans contrôle de phase. Même le maillage le plus indulgent perd 18,90 % du volume, sur cette seule journée. Cela ne qualifie ni l'heure de réception, ni un gain de prévision, ni un maillage optimal. Aucun prix ou cas publié ni réserve ouverte.
