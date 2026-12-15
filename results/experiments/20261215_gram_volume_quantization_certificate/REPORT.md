# GRAM — Un volume presque identique peut changer le token

Le [contrôle Bitstamp](../20261215_world_bitstamp_receipt_two_dates/REPORT.md) a montré que l’OHLC peut coïncider exactement tandis que le volume diffère d’une unité décimale. Cette fixture ne lit aucun cours : seul le volume est perturbé d’une unité de chaque côté, et la règle binaire est « strictement au-dessus du seuil ».

| Ensemble | Cas | Changement du bit naïf | Signe OHLC inchangé | Bit volume certifié |
|---|---:|---:|---:|---:|
| Centres −1, 0, +1 unité autour du seuil | 18 | 4 | 18 | 6 |
| Centres de contrôle −2 et +2 | 12 | 0 | 12 | 12 |

Le certificat garde le bit uniquement quand les bornes −1 et +1 donnent la même réponse (monotonie). Il ne commet aucune erreur sur le sous-ensemble déclaré stable. Sans le champ volume, le signe reste connu dans tous les cas, mais on perd les distinctions d’amplitude de volume. Le compromis est un champ troisième état « incertain », qui ne doit pas être interprété comme un volume faible, plat ou une absence de données.

Pour un rejeu, consigner le seuil hérité de TRAIN, appliquer la garde uniquement si la précision admissible de la source est établie, puis mesurer token identique et couverture à dates appariées. La tolérance de la fixture ne prouve pas une borne du marché ; le comparatif de prix ne teste aucun score de prévision. [Protocole avant mesure](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
