# VALID : moins d’erreur probabiliste, pas encore plus de bonnes directions

Dans ce lot défini de sept branches principales J+1 (sans sélectionner les variantes après lecture), **5 sur 7** améliorent le Brier dans les deux plis, mais seulement **1 sur 7** améliore le point de précision équilibrée dans les deux. **Aucune** ne dépasse 60 %, ni ne garde un écart positif contre TWIN à la borne basse des deux intervalles. La marge Binance d’une heure est le seul point cohérent en BA, mais les bornes basses sont −0,79 et −3,19 points. Son premier pli est le second semestre de 2020 (184), pas une année de 366 jours.

| Branche | Écart BA 2020, points | Écart BA 2021, points | Brier meilleur à chaque pli |
|---|---:|---:|---|
| [marge d’une heure Binance](../20261215_d1_eth_summary_1h_buffer/REPORT.md) | 2.83 | 0.66 | Oui |
| [mèches synchronisées](../20261215_d1_wick_body_coupling/REPORT.md) | -1.79 | -2.25 | Non |
| [perte de variation multirésolution](../20261215_d1_variation_resolution_loss/REPORT.md) | -0.09 | -2.22 | Oui |
| [poids favorable aux grands mouvements](../20261215_d1_amplitude_train_weights/REPORT.md) | 2.48 | -1.38 | Oui |
| [surprise de volume à la même heure](../20261215_d1_same_hour_volume_surprise/REPORT.md) | 2.73 | -2.75 | Oui |
| [rendements Nasdaq retardés](../20261215_d1_nasdaq_recent_context/REPORT.md) | -1.78 | -1.08 | Non |
| [interaction avec âge ouvré](../20261215_d1_weekday_age_isolation/REPORT.md) | -0.19 | 0.25 | Oui |

Le résultat ne démontre ni une meilleure calibration pure (le Brier agrège plusieurs effets), ni une probabilité de dépasser le seuil. Il distingue un progrès de score probabiliste d'une correction durable du signe au **seuil déjà fixé**. Suite utile : décomposer les améliorations de Brier selon que la décision change ou non, et éviter d'ajuster le seuil sur ces mêmes monitorings. Cohortes chevauchantes, pas de test indépendant ni de pooling sans distinction. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `node check.js <results/experiments>` avec vérification des empreintes Git des sept blobs sources.