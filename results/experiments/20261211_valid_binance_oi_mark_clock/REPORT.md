# Intérêt ouvert Binance : le notionnel contient le prix de marquage

Sur les [cinq jours d’intérêt ouvert épinglés](../20261211_world_binance_metrics_first/REPORT.md), confronter montant notionnel / quantité de contrats USD-M aux bougies de marquage à cinq minutes dans la [même archive officielle](https://data.binance.vision/). Pas de jointure interjours. **1 429 timestamps** acceptent les quatre comparaisons.

| Prix témoin | Accord à moins d'un point de base |
|---|---:|
| Ouverture étiquetée t | 1 335 / 1 429 |
| Clôture de la bougie précédente | 1 337 / 1 429 |
| Clôture de la bougie étiquetée t, cinq minutes plus tard | 75 / 1 429 |
| Ouverture cinq minutes plus tard | 82 / 1 429 |

La valorisation correspond à la frontière t et non à la fin de la bougie qui débute à t. Le témoin ouverture est meilleur sur les deux premières dates ; la clôture précédente l'est sur les deux dernières, donc ne pas figer une priorité systématique. **Le notionnel n'est pas un deuxième signal d'intérêt ouvert indépendant du prix**. Garder la quantité pure et le prix de marquage séparés dans toute grammaire. Ce résultat ne prouve pas l'heure de première réception du relevé : garder une marge et un témoin retardé ; aucun modèle entraîné.

Rejouer `python audit.py cache-metrics cache-mark`. Contrôle des SHA-256 officiels sur les bougies ; les métriques sont épinglées dans la collecte précédente. Aucun prix ni observation individuelle publié.
