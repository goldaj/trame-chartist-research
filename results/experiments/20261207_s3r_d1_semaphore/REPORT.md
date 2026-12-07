# D1-214 — SEMAPHORE : la répétition des avis ne bat pas TWIN

Les directions passées de trois prévisions gelées forment des mots de trois bits, comparés au mot du jour. Le token note répétition, similitude par bit et longueur de la suite récente. Il n'utilise pas les directions réalisées pour former ces champs.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| SEMAPHORE | 54,4607 % | 0,247838 | 78 |
| Marges seules | 54,1476 % | 0,247754 | 35 |
| Historique des jours 8 à 14 | 54,0286 % | 0,247847 | 67 |

−0,060 point vs TWIN, IC95 % apparié [−1,184 ; +1,080]. 14/55 mois actifs devant TWIN. La répétition récente bat de peu les deux variantes ajustées en point brut, mais l'intervalle de chaque effet inclut zéro, et le Brier est moins bon que celui de TWIN. Aucun nouveau repère.

1 826 clôtures 2017–21 ; tests de suite, futur, trou et masquage des étiquettes test ; deux exécutions identiques. Protocole `6a278d59baba816c9adff580f84829659b72eea4`. Code `research/s3r_d1/semaphore_d1_214.py` ; `python -m research.s3r_d1.semaphore_d1_214 --out daily214`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
