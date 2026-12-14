# D1 : ajouter le corpus ETH dégrade ce décodeur BTC

Sur les mêmes **149 jours BTC** d’août à décembre 2021, TWIN **57,036 %** de précision équilibrée. Les modèles voient le même nombre de dates TRAIN (175) ; le pool a deux exemples par date, mais le **même poids total** que BTC seul. Trois blocs causaux 7 h / 8 h / 8 h observés, puis une heure de marge avant l'origine.

| Apprentissage | Précision équilibrée | Brier | Réparations / dommages vs TWIN |
|---|---:|---:|---:|
| BTC seul | 56,342 % | 0,249017 | 27 / 28 |
| ETH seul, transféré à BTC | 50,802 % | 0,267127 | 29 / 38 |
| BTC + ETH | 52,207 % | 0,254569 | 23 / 30 |
| BTC + ETH avec réponses ETH décalées en TRAIN | 56,198 % | 0,248026 | 40 / 41 |

Les vraies étiquettes ETH dégradent le résultat de **4,135 points** face au modèle BTC seul. Le témoin décalé garde un résultat proche de BTC seul : doubler les lignes du même calendrier ne crée pas deux fois plus d’information. Cela n'exclut ni d’autres actifs ni d’autres régimes ; c’est un petit test de transfert, pas une conclusion générale. Sur le TRAIN BTC, 174 des 175 cibles Binance coïncident avec la cible TWIN. Aucun LABEL ETH MONITOR utilisé.

Précontrôle UTC (3 fixtures) passé. Quatre dates TRAIN non appariées, trois dates BTC MONITOR rejetées ; aucun remplissage. Les 23 empreintes d'archive sont dans [metrics.json](metrics.json), sources Binance spot publiques. Rejeu `python replay.py ARCHIVES_BTC ARCHIVES_ETH TWIN.npz` avec NumPy/scikit-learn. Aucun réglage secondaire ni accès à la réserve.
