# D1-182 HOURRELAY — les surprises horaires comme contexte quotidien

[Protocole](../../../research/s3r_d1/PROTOCOL_182_HOURRELAY.md) · [Code](../../../research/s3r_d1/hourrelay_d1_182.py) · [Métriques](metrics.json)

Trois champs issus des écarts entre résultats déjà connus et probabilités de CUT H1 : moyennes signées des 23 heures terminées avec une heure de délai. Pas d'usage de la clôture à t ni du jour à prédire. Cohorte de 1 826 dates UTC Bitstamp 2017–21 ; 1 820 jours admissibles, 1 703 ajustés après minimum TRAIN.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| Surprises CUT | 53,04 % | 0,248298 | 150 |
| Surprises de 24 h plus tôt | 52,72 % | 0,248368 | 226 |
| Écarts au prior horaire | 53,08 % | 0,248350 | 147 |

Écart −1,48 point contre TWIN, intervalle apparié mensuel 95 % [−3,060 ; −0,005] points et 14 mois gagnés sur 56 ; le témoin basé sur le seul prior obtient une meilleure exactitude en brut. La variante ne satisfait aucun des trois critères corrigés pour avancer. Masse de décisions changées : 8,11 %. Ne pas élargir cette agrégation.

Horloge, trou, isolement des observations à t ou après, repli sur la référence et double replay exact vérifiés. Aucune réserve 2022–26 ni PnL. Rejouer avec CUT54 et TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.hourrelay_d1_182 --out daily182`.
