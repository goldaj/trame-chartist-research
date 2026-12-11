# VALID · ZEC J+1 : retrait d’un mois entier du premier pilote

Audit descriptif, sans nouvel entraînement. À partir des seuls [agrégats publiés](../20261211_d1_zec_transfer_first_pass/metrics.json), le [script](valid_zec_leave_month.cjs) énumère les effectifs entiers compatibles avec la précision équilibrée par mois et globale, à `1e-10` près. Les deux solutions correspondent au même résultat à permutation des étiquettes près. Aucune prévision individuelle ni série de prix n'est nécessaire.

| Mois retiré | Jours restants | Écart vs EMA 50/200 | Écart vs persistance |
|---|---:|---:|---:|
| Juillet | 70 | +6,04 points | +6,12 points |
| Août | 57 | +14,29 points | +4,55 points |
| Septembre | 49 | +12,22 points | +2,94 points |
| Octobre | 55 | +12,23 points | +9,65 points |

**Le gain descriptif ne dépend d’aucun mois pris seul.** Il reste exploratoire : quatre blocs au total, les trois restants après chaque retrait ne sont pas un nouvel échantillon, et les effets intra-mois changent de signe. Le score face à la persistance n’est pas confirmé sur une autre période. Reproduire sans retoucher les règles, avec les mêmes témoins, sur un historique non chevauchant. Ni promotion ni ouverture de réserve.

Rejeu : `node results/experiments/20261211_valid_zec_d1_leave_month/valid_zec_leave_month.cjs results/experiments/20261211_d1_zec_transfer_first_pass/metrics.json`. Le script et l’énumération indépendante donnent des résultats identiques.
