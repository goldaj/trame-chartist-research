# D1 · Le vote ZEC n’améliore pas TWIN à J+1

Sur **532 jours appariés** en 2020 et janvier–octobre 2021, les lectures BTC 2 j et 6 j s’opposent 149 fois. Utiliser ZEC pour trancher donne **53,551 %** de précision équilibrée contre **55,572 % TWIN**, **53,461 %** pour BTC 6 j sur conflit et **53,011 %** pour ZEC retardé de trois jours supplémentaires. Trente décisions modifiées, dix réparations et vingt nouvelles erreurs.

| Lot | Jours appariés | TWIN | ZEC frais |
|---|---:|---:|---:|
| 2020 | 286 | 54,306 % | 53,583 % |
| Jan.–oct. 2021 | 246 | 56,565 % | 53,273 % |
| Avec TWIN par défaut hors support | 1 826 | 54,521 % | 53,944 % |

Sous la référence dans les deux périodes, comme le [test correspondant à H+1](../20261211_h1_btc_zec_conflict/REPORT.md). Ne pas retoucher les seuils sur ce lot. Les 22 archives épinglées ont été récupérées de nouveau et contrôlées ; prétest des marqueurs de clôture UTC passé, contrôle de regroupement indépendant, vérité terrain égale aux clôtures BTC sur toutes les dates appariées, deux exécutions identiques, aucun apprentissage. [Protocole](PROTOCOL.md) · [Collecte](rehydrate.py) · [Code](replay.py) · [Agrégats](metrics.json).
