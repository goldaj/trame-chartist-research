# D1-207 — SCALEECHO : la cohérence des mouvements ne bat pas TWIN

Les rendements de 2, 3 et 6 heures sont comparés à l'énergie des rendements H1 de la même journée, séparément par signe. Un témoin conserve les amplitudes sans carré, l'autre déplace les frontières des blocs.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| SCALEECHO | 53,8595 % | 0,247745 | 20 |
| Amplitudes | 53,8595 % | 0,247758 | 28 |
| Phase décalée | 53,6138 % | 0,247800 | 42 |

−0,661 point vs TWIN, IC95 % apparié [−1,306 ; −0,130], une année sur cinq devant TWIN. Même score brut que le témoin d'amplitude mais changements distincts. Aucune amélioration de direction ou de Brier face à TWIN.

1 826 clôtures 2017–21 ; fixture de sommation à clôture identique, borne, échelle, trou, futur, deux exécutions identiques. Protocole `d641cd638dac377409eb2fd6c644a415eeaeafa1`. Code `research/s3r_d1/scaleecho_d1_207.py` ; `python -m research.s3r_d1.scaleecho_d1_207 --out daily207`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
