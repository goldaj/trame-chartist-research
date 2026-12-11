# VALID · Le témoin nominal J+1 garde un signe positif, mais son ampleur varie

[Protocole avant nouvel ajustement](PROTOCOL.md), deux relectures aux mesures identiques. Même règle, 493 origines de correction, 1 826 jours au total. Lecture par fenêtres d'entraînement ; émargement de 20 jours. Les scores concernent **toutes** les origines, pas seulement la zone où une correction est permise.

| TRAIN | Clôtures TRAIN | Témoin nominal routé | Écart vs TWIN |
|---|---:|---:|---:|
| 2012–2014 isolé | 222 | 55,360 % | +0,839 pp |
| 2015–2016 isolé | 188 | 55,063 % | +0,542 pp |
| 2013–2016 initial | 348 | 55,639 % | +1,119 pp |
| 2012–2016 étendu | 414 | 54,970 % | +0,449 pp |

Le signe reste positif même pour les deux fenêtres TRAIN disjointes, mais ces quatre bras partagent le même **MONITOR**. Le gain maximal ne se reconduit pas avec l’entraînement étendu et la borne exploratoire pour l’ensemble des comparaisons de cet audit est légèrement négative pour le bras d'origine vs TWIN (−0,103 pp). Aucun nouveau seuil ou choix après observation. Cet effet justifie un contrôle de stabilité sur un autre flux correctement horodaté, pas une promotion ni l'ouverture de la réserve. [Code](../../../research/trame_parallel/valid_d1_release_order_train_windows.py) · [Mesures](metrics.json).