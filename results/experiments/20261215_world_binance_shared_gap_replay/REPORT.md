# WORLD — Les treize trous communs Binance forment six blocs, Bitstamp reste actif

Les quatre archives Binance complètes ont les mêmes **13 heures manquantes**. Bitstamp BTC/USD présente une bougie avec volume positif dans chacune des 13 heures appariées. Chaque bloc recoupe un avis officiel de maintenance **spot** de Binance, mais l’archive ne suffit pas à déduire le moment exact de reprise.

| Trou des quatre paires (UTC, début inclus, fin exclue) | Reprise indiquée par Binance |
|---|---|
| 11 fév., 04:00–05:00 | [05:00](https://www.binance.com/en/support/announcement/detail/aad7639a0ed9424bad585b508a61a433) |
| 6 mars, 02:00–03:00 | [Début annoncé à 02:00, environ une heure de maintenance](https://www.binance.com/en/support/announcement/detail/f02cab4e685b46da803bb0a680546d4b), avis de fin non retrouvé |
| 20 avr., 02:00–04:00 | [04:30](https://www.binance.com/en/support/announcement/detail/1ff4855808344ad49265ea14a03b32bb) |
| 25 avr., 05:00–08:00 | [08:45](https://www.binance.com/fr-AF/support/announcement/detail/8acdc6f4ce0e43c6a402475d35ce41ac) |
| 13 août, 02:00–06:00 | [06:30](https://www.binance.com/en/support/announcement/detail/3ef1861772a44c67acc2c9f5ec9f87e4) |
| 29 sept., 07:00–09:00 | [09:00](https://www.binance.com/en/support/announcement/detail/f72eb94584fa47a586127ff5149ef83c) |

**Nouveau contrôle : trois bougies de reprise ont un horaire d’ouverture encodé 30 à 45 min avant la reprise annoncée**, malgré une clôture nominale normale et du volume positif (20 et 25 avril, 13 août). Ne pas les traiter comme des heures effectivement actives de bout en bout ; les qualifier « reprise partielle d’après avis », en distinguant annonce et première transaction mesurée. Le 6 mars, ne pas déduire l’heure de reprise de la seule présence de la bougie. Cela ne reconstruit aucun prix Binance et ne met pas en défaut les tests précédents, dont le masque portait sur l’heure nominale. Faire une sensibilité séparée si une stratégie utilise volume ou déséquilibre durant ces reprises. Aucun fit, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
