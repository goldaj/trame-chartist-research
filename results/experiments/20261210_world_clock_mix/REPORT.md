# WORLD · Les bons blocs tombent-ils ensemble plus souvent qu’attendu ?

Les décisions gelées de WORLDHOUR et WORLDTOKEN donnent **143** tokens exacts sur 6 599 heures et **6** sur 274 jours. On laisse BTC, CPI et M2 alignés. On décale uniquement les suites de réussite d’ETH et d’or (PAXG) dans leur mois, puis dans le même mois et le même créneau UTC, pour voir ce que donnerait une autre coïncidence des réussites. Chaque suite garde son nombre de réussites par groupe.

| Token complet | H+1 | J+1 |
|---|---:|---:|
| Observé | 143 | 6 |
| Décalage par mois, moyenne [quantiles 2,5–97,5 %] | 124,6 [105 ; 146] | 4,4 [1 ; 9] |
| Décalage par mois et heure / jour de semaine | 125,2 [106 ; 146] | 5,0 [2 ; 9] |

La coïncidence réelle dépasse la moyenne des deux témoins, mais reste dans leur plage descriptive. Pas de preuve qu’un décodeur commun puisse en tirer un gain, ni que les erreurs soient indépendantes. Les groupes quotidiens sont courts ; les rotations y offrent peu de variations. On décale des verdicts après coup, jamais des données injectées dans une prévision. Aucun réentraînement, aucun score de direction BTC, réserve fermée.

Deux relectures identiques. Pour reproduire à partir des archives privées épinglées : `PYTHONPATH=. python research/trame_parallel/world_clock_mix.py <archive_h1> <archive_d1>`.
