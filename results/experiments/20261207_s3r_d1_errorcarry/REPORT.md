# D1-205 — ERRORCARRY : garder l'erreur d'arrondi ne bat pas TWIN

Une grammaire sur cinq symboles reporte les petits fragments de rendement qui ne passent pas l'arrondi à l'heure suivante. Elle préserve ainsi certains déplacements faibles que l'arrondi ponctuel annule. Les ratios sont réglés par la variation de la journée précédente.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| Avec report d'erreur | 53,8511 % | 0,247760 | 96 |
| Arrondi seul | 53,9104 % | 0,247748 | 85 |
| Impulsion alternée | 53,5798 % | 0,247887 | 69 |

−0,670 point vs TWIN, IC95 % apparié [−1,750 ; +0,439] et deux années sur cinq devant lui. Le retour d'erreur n'améliore ni direction ni Brier. L'arrondi simple se comporte un peu mieux ; les intervalles appariés restent compatibles avec zéro entre variantes.

1 826 clôtures 2017–21 ; fixture de déplacement répété sous-unités, échelle, trou, futur, deux exécutions identiques. Protocole `577bcb526404732f12746a7d78300d7b3d3daac6`, sous le nom de travail DITHER ; nom de publication ERRORCARRY pour éviter un doublon avec D1-106 (un test de bruit sur les clôtures, mécanisme différent). Code `research/s3r_d1/dither_d1_205.py` ; `python -m research.s3r_d1.dither_d1_205 --out daily205`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
