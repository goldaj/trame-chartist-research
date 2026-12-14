# J+1 — le vote des motifs ne fait pas mieux que TWIN

Sur **729 jours** appariés en 2020–21, avec 23 heures closes au plus tard t−1h, 194 dates ont au moins un motif et 177 ont un vote non neutre. Sur ces mêmes dates :

| Choix du sens, avec repli TWIN | Score local | Score global | Réparations / dommages |
|---|---:|---:|---:|
| TWIN | 56,473 % | 54,521 % | référence |
| Orientation des motifs | 56,498 % | 54,529 % | 41 / 41 |
| Rendements des heures contributrices | 53,571 % | 53,333 % | 38 / 63 |
| Ensemble des 23 rendements | 53,028 % | 53,148 % | 42 / 67 |

Le motif gagne nominalement **0,025 point** localement, IC95 descriptif par mois **[−2,754 ; +2,860]**. Il fait moins mal que substituer un vote de prix naïf, pas mieux que conserver TWIN. Même une sélection parfaite des 77 erreurs accessibles sur le masque plafonne globalement à **58,750 %**, pas un score. Ne pas retoucher le seuil ou l'orientation sur ces mêmes dates. Vérifications UTC (trois fixtures) passées, aucune réserve ni prévision individuelle publiée.

Reproduction : `python d1_binary_arrow_routing.py` depuis la racine des sorties gelées, avec les modules de [qualification de motif](../20261214_valid_binary_arrow_market/REPORT.md), du [lecteur](../20261214_valid_saturated_walk_market/REPORT.md) et les deux empreintes du [quorum prix](../20261214_d1_saturated_walk_quorum/REPORT.md).
