# D1-212 — STRATUM : regrouper les journées par volume tardif ne bat pas TWIN

On forme quatre paires après avoir trié les huit dernières journées par étendue du mouvement multipliée par la part de volume en fin de séance. Le token contient direction et efficacité des déplacements par paire.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| STRATUM | 51,3508 % | 0,247860 | 430 |
| Étendue seule | 51,7408 % | 0,247172 | 454 |
| Volumes décalés d'un jour | 52,4105 % | 0,247819 | 439 |

−3,170 points vs TWIN, IC95 % apparié [−5,295 ; −1,198]. Aucun pli annuel au-dessus de TWIN. L'étendue seule améliore légèrement le score probabiliste mais détériore la direction ; le volume la détériore davantage. La variante modifie une masse équilibrée de 23,61 %, sans améliorer le résultat.

1 826 clôtures 2017–21 ; fixture de réorganisation par volumes, échelle, trou et futur, deux exécutions identiques. Protocole `c7079ed1987cb5fcb6a7a3e1dea6de9264e1039b`. Code `research/s3r_d1/stratum_d1_212.py` ; `python -m research.s3r_d1.stratum_d1_212 --out daily212`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
