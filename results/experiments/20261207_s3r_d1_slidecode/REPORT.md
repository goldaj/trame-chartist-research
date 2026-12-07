# D1-208 — SLIDECODE : la comparaison à la même heure n'aide pas

On encode le rang d'un rendement horaire par rapport à la même heure sur les sept jours précédents, puis la fréquence des extrêmes. Les témoins utilisent soit toutes les heures antérieures, soit un décalage d'horloge.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| SLIDECODE | 52,4189 % | 0,248020 | 109 |
| Comparaison toutes heures | 53,6900 % | 0,247822 | 95 |
| Référence décalée de 7 heures | 54,0294 % | 0,247742 | 139 |

−2,102 points vs TWIN, IC95 % apparié [−3,342 ; −0,828]. Aucun pli annuel devant les trois comparateurs ; le Brier baisse aussi en qualité. L'hypothèse spécifique de phase horaire n'aide pas ici.

1 826 clôtures 2017–21 ; fixture (phase distincte, histogramme identique) et égalités, échelle, trou, futur, deux exécutions identiques. Protocole `24cc34c925283440cdee10747f640c286b6d4551`. Code `research/s3r_d1/slidecode_d1_208.py` ; `python -m research.s3r_d1.slidecode_d1_208 --out daily208`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
