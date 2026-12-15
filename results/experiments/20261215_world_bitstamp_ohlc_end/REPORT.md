# WORLD — Bitstamp OHLC : end ne garantit pas une bougie fermée à la date demandée

Test du 15 décembre 2026 sur des requêtes publiques limit=1, step=3600, exclude_current_candle=true visant uniquement le **1er janvier 2021**. Pas de compte ni d’ordres. La [documentation Bitstamp](https://www.bitstamp.net/api/#tag/Market-info/operation/GetOHLCData) indique que l’option exclut la bougie courante ouverte ; elle ne garantit pas que la dernière ligne est déjà close au temps historique passé comme end.

| end UTC | Timestamp retourné | Fin nominale avec timestamp d’ouverture | Fin au-delà de end |
|---|---|---|---:|
| 12:00:00 | 12:00:00 | 13:00:00 | 3 600 s |
| 12:00:01 | 12:00:00 | 13:00:00 | 3 599 s |
| 12:59:59 | 12:00:00 | 13:00:00 | 1 s |

Avec la convention d’ouverture TRAME, les trois appels incluent la barre débutant à 12 h, même au moment où elle commence. **Un replay à une origine t doit filtrer explicitement timestamp + step ≤ t**, puis vérifier la disponibilité réelle pour bénéficier de l’égalité. Pour la production, horodater séparément l’arrivée du message qui confirme la fermeture. Ce sondage actuel d’une journée ancienne n’établit ni l’heure de réception de ces chandelles en 2021 ni une fuite existante dans les scripts TRAME, qui ajoutent déjà la durée dans le lecteur audité précédemment. Aucun prix n’est enregistré dans les agrégats ni publié.

[Protocole avant appels](PROTOCOL.md) · [Script](check.py) · [Résultats](metrics.json).
