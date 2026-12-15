# D1 · Le panel ETH/BTC entre places est complet, mais l’avance ne résiste pas au délai

Grâce aux [closes D1 natives validées](../20261215_world_binance_native_daily_match/REPORT.md), la couverture du test passe de 130/184 jours à **184/184** en 2020 S2, et de 211/365 à **365/365** en 2021. TRAIN commun **135 puis 319** origines, contre 62 et 211 avec les closes issues de 24 H1 strictes. Même cible Bitstamp, même masque et seuil entre places. Le repère TWIN reste **55,903 % puis 55,698 %**.

| Résumé BTC+ETH | 2020 S2 | 2021 |
| --- | ---: | ---: |
| Bitstamp USD, clôture nominale | 56,399 % | 56,060 % |
| Binance USDT, clôture nominale | 56,151 % | 56,060 % |
| Bitstamp USD, données retardées d’un jour | 55,605 % | 52,543 % |
| Binance USDT, données retardées d’un jour | 54,911 % | 53,078 % |

À la frontière nominale en 2021, les deux fusions corrigent 36 erreurs et en ajoutent 35 ; IC95 [−3,464 ; +3,929] points vs TWIN dans les deux cas. Avec délai d’un jour les deux baissent sous TWIN. Elles font alors un peu mieux que leur propre BTC seul retardé, mais les comparaisons ne passent pas l’incertitude (sur Binance, +1,378 point, IC95 [−1,105 ; +4,103]). Le témoin ETH synthétique qui réutilise BTC/USD fait 56,327 % en 2021 sans délai, mais **52,797 %** avec délai ; il n’est pas indépendant.

Le manque de bougies n’explique donc pas à lui seul l’échec du premier essai. Les clôtures nominatives ne certifient pas un reçu historique au point de prévision, et imposer systématiquement un jour peut aussi effacer de l’information authentique ; ne pas déduire d’ici un délai minimal réel. Rejouer depuis le checkout avec `PYTHONPATH=. python check.py <pilote transfert épinglé> <json BTC D1> <json ETH D1> <arguments du pilote transfert d’origine>`. Aucun niveau, prix par cas ou accès à la réserve.