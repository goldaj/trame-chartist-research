# H1-279 — RIBBON : aligner les niveaux ne bat pas CUT

Deux moitiés de 16 heures sont comparées via quatre blocs homologues. Le token principal compte les hausses moins les baisses en position alignée ; un témoin compare toutes les paires et l'autre décale le bloc récent.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| Alignement RIBBON | 55,4688 % | 0,245602 | 1 678 |
| Toutes paires | 55,4899 % | 0,245594 | 1 718 |
| Décalage d'une position | 55,5294 % | 0,245597 | 1 725 |

−0,245 point vs CUT, IC95 % apparié [−0,452 ; −0,039]. L'alignement ne bat ni CUT ni les points bruts des témoins ; 21/59 mois devant CUT. Le Brier légèrement meilleur ne compense pas ce constat et n'est pas propre au candidat. Rien à promouvoir.

43 800 origines 2017–21 ; fixture mêmes multiensembles mais domination alignée différente, échelle, trou, futur et labels test ; deux exécutions identiques. Protocole `69062b9da253c145d8db8099f8c4d14b538d787d`. Code `research/s3r_exotic/ribbon_h1_279.py` ; `python -m research.s3r_exotic.ribbon_h1_279 --out exotic279`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
