# D1-215 — FOG : donner plus de poids au récent ne bat pas TWIN

Les trois recalibrages utilisent la même information. Seuls changent les poids des dates TRAIN : uniformes, pondérés avec demi-vie de 180 jours, ou fenêtre fixe de 365 jours.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| FOG, demi-vie 180 jours | 54,0543 % | 0,247782 | 45 |
| Historique croissant uniforme | 54,0883 % | 0,247764 | 36 |
| Fenêtre de 365 jours | 53,7747 % | 0,247806 | 46 |

−0,466 point vs TWIN, IC95 % apparié [−1,113 ; +0,170] ; 10/56 mois actifs devant lui. Le retour régulier aux données récentes ne suffit pas pour ce recalibrage. Il n'y a pas de meilleur choix de fenêtre établi sur ce lot.

1 826 clôtures 2017–21 ; fixtures demi-vie et fenêtre, témoin uniforme, remplacement des labels test ; deux exécutions identiques. Protocole `b177b26deb3b59d50bc83e2ca77f843fe1152499`. Code `research/s3r_d1/fog_d1_215.py` ; `python -m research.s3r_d1.fog_d1_215 --out daily215`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
