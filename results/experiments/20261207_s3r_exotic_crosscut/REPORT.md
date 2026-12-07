# H1-290 — CROSSCUT : la force des retournements ne bat pas CUT

Deux rendements successifs de signes opposés s'annulent à hauteur du plus petit module. Quatre blocs de huit heures décrivent la quantité totale ainsi annulée et son signe net. Témoins : fréquence des inversions seule et rendements tournés au sein des blocs.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| CROSSCUT | 55,6567 % | 0,245639 | 177 |
| Fréquence simple | 55,6448 % | 0,245644 | 179 |
| Bloc tourné | 55,6683 % | 0,245646 | 152 |

−0,058 point vs CUT, IC95 % apparié [−0,116 ; −0,003] et 21/59 mois devant CUT. Aucun gain du jeton fondé sur l'annulation, malgré un Brier essentiellement inchangé. Seulement 0,405 % de masse équilibrée de décisions modifiées.

43 800 origines 2017–21 ; fixtures d'amplitude à signes identiques, quantité nulle, rotation, échelle, trou, futur et labels test ; deux exécutions identiques. Protocole `de51a9feb5a702e2f0b15625917f7b066b93811c`. Code `research/s3r_exotic/crosscut_h1_290.py` ; `python -m research.s3r_exotic.crosscut_h1_290 --out exotic290`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
