# Réponses en retard : 22 retours ignorés sans changer une décision

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux rejeux `node replay.js` identiques, 96 origines avec 48 cibles de chaque classe.

| Horloge | Dernière arrivée | Dernière origine reçue | Expert 0 fixe | Mises à jour en arrière évitées | Décisions différentes entre routeurs |
|---|---:|---:|---:|---:|---:|
| Délai fixe | 85,417 % | 85,417 % | 50 % | 0 | 0 |
| Délai variable | 78,125 % | 78,125 % | 50 % | 22 | 0 |

Les 22 retours hors ordre ont reculé l’état du traitement naïf, mais pas modifié le choix à l’instant où il a été noté sur cette séquence. La perte avec un délai variable touche donc les deux règles. Garder l'origine la plus récente déjà reçue préserve la monotonie de l'état, pas une hausse de précision. Ce contrôle ne quantifie ni les retards réels ni l’effet sur le marché ; ne pas retoucher les phases de la fixture pour forcer un gain. Aucun backtest ou accès à la réserve.
