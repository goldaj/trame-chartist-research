# J+1 : minuter la course volume–amplitude ne relève pas TWIN

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Source Bitstamp et test H+1](../20261212_h1_volume_range_race/REPORT.md). **356 jours d’ajustement** 2020, **364 jours appariés** 2021. Contrôle UTC et 24 heures par jour complet. Le volume et l'amplitude franchissent chacun leur seuil lors de 311 jours ; la lecture M1 lève l'égalité H1 dans 14 jours.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | **55,838 %** | **0,249992** | – |
| Calibration seule | 55,838 % | 0,251015 | 0 / 0 |
| Dépassements sans ordre | 53,274 % | 0,252140 | 8 / 17 |
| Ordre H1 | 53,274 % | 0,251964 | 8 / 17 |
| Ordre M1 | 53,274 % | 0,252024 | 8 / 17 |

Le classement de l'heure exacte ou de la minute n'améliore pas la décision agrégée. L'écart à TWIN de **−2,564 points** a un intervalle descriptif de **[−6,515 ; +1,358]**. Le score Brier ne s'améliore pas. Pas de nouveau seuil, d'étiquette réservée ni de scénario de rentabilité. Résultats agrégés seuls.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_volume_range_race/check.py results/experiments/20261212_h1_volume_range_race/check.py`.