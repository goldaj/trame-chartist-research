# H1-341 TAPEMID — revue à mi-budget

[Protocole](../../../research/s3r_exotic/PROTOCOL_341_TAPEMID.md) · [Code](../../../research/s3r_exotic/tapemid_h1_341.py) · [Mesures](metrics.json)

97,33 MiB chargés, 94,67 restants. 20 dates TRAIN et 6 MONITOR, au plus 460 et 138 origines ; restent 12 et 4 dates minimales. Les 16 dates nécessaires représenteraient 64,89 MiB à la moyenne, 65,84 à la médiane, 92,02 au p90, et 128 au plafond par date. Le p90 passe avec seulement 2,64 MiB de marge et ne garantit ni couverture ni absence de refus. Moyenne max nécessaire : 5,92 MiB/jour qualifié. Conserver les deux refus comme défauts, pas de réessai ni plafond relevé.

Poursuivre par au plus deux dates fixées par lot, vérifier leurs coûts réels ; nouvelle revue au plus tard à 128 MiB et arrêt avant toute acquisition qui pourrait franchir le plafond dur de 192 MiB. Pas de nouvelle requête dans ce cycle, aucun fit, cible ou réserve ; deux lectures locales identiques.
