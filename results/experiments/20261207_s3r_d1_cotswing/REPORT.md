# D1-198 — COTSWING : pas de gain quotidien pour les positions CFTC

Le test quotidien conserve le codage, les conventions de disponibilité et les contrôles de [COTMARGIN horaire](../20261207_s3r_exotic_cotmargin/REPORT.md), avec la marge quotidienne de TWIN et la cible du lendemain.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | 0 |
| Positions +1 jour | 54,3259 % | 0,247759 | 74 |
| Âges seuls | 54,5547 % | 0,247719 | 76 |
| Positions décalées d'un rapport | 54,3430 % | 0,247770 | 73 |
| Positions +2 jours | 53,9443 % | 0,247658 | 80 |

1 826 clôtures cibles 2017–21 ; 1 182 admissibles, 1 059 ajustées correspondant à 154 rapports distincts pour le bras principal et 39 mois. Écart principal −0,195 point vs TWIN, IC95 % apparié [−1,015 ; +0,628] point, 16/39 mois gagnés contre TWIN. Sur les seules origines ajustables : 54,3290 % contre 54,6167 % pour TWIN. Le Brier légèrement meilleur du bras à +2 jours ne s'accompagne pas de plus de directions correctes. Conclusion commune aux deux horizons pour ce codage : le contenu de positions ne bat pas les repères établis, même avec traitement prudent des dates.

TWIN exact hors admissibilité, tests de causalité et de contrôle temporel, et second calcul identique avant livraison. Réserves intactes et aucun ordre. Le pied éditorial reste une convention de disponibilité, pas une preuve de l'historique de publication. Protocole `78d72ced798da21ef5496e4cdc8c870ac784d7ea`. Code `research/s3r_d1/cotswing_d1_198.py`. Commande `python -m research.s3r_d1.cotswing_d1_198 --out daily198`. [Métriques et provenance](metrics.json).
