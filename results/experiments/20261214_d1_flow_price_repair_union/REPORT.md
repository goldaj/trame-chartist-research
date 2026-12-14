# J+1 — le flux Bitfinex ajoute trois corrections inédites au témoin prix

Les deux bras de [flux Bitfinex](../20261214_d1_bitfinex_four_window_pilot/REPORT.md) couvrent 43 jours, tous inclus dans les 729 jours du [pilote prix Bitstamp](../20261214_d1_saturated_walk_quorum/REPORT.md). Parmi les **huit erreurs TWIN distinctes que le flux aurait pu réparer**, cinq sont déjà réparables par un des bras prix. Il reste **trois nouvelles dates** (0,161 point de précision équilibrée sur l'ensemble des 1 826 jours si elles étaient toutes reconnues sans fausse bascule).

| Oracle rétrospectif (jamais un score) | Erreurs TWIN réparables | Plafond |
|---|---:|---:|
| Prix seul | 152 | 62,801 % |
| Flux seul | 8 | 54,953 % |
| Prix et flux | 155 | 62,962 % |

Le nombre d'erreurs réparables **ne suffit pas** : en prédiction non sélectionnée, le bras prix à rendement net répare 117 cas mais en dégrade 158. Les fenêtres de prix et de flux diffèrent : ce tableau mesure le recouvrement, pas un effet causal de la source. Il confirme l'intérêt d'un routeur qui prouve sur de nouvelles dates qu'il sait identifier quelle proposition croire ; il ne valide ni ce routeur ni les 60 %. Ne pas réoptimiser sur les 43 dates.

Reproduction : `python d1_flow_price_repair_union.py <archive admise>` à la racine des sorties gelées, avec les modules des deux pilotes et du [gate Bitfinex](../20261214_h1_bitfinex_first_passage_pilot/REPORT.md). Pas de publication de données individuelles, réserve fermée.
