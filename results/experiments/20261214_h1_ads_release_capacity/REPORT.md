# ADS H+1 : assez d’heures couvertes, pas de ciblage détecté

CUT **55,714 %** sur 43 800 origines. Fenêtres après la date certaine, garde au minuit local suivant (réception non mesurée). Le plafond compte des réparations parfaites, pas des prédictions.

| Fenêtre | Éditions | Heures uniques | Erreurs accessibles | Plafond | Placebo (P5/médiane/P95) |
|---|---:|---:|---:|---:|---|
| 12 h | 439 | 5 268 | 2 365 | 61,124 % | 61,069 / 61,126 / 61,185 % |
| 24 h | 438 | 10 512 | 4 679 | 66,395 % | 66,365 / 66,450 / 66,535 % |
| 48 h | 437 | 17 472 | 7 746 | 73,401 % | 73,191 / 73,325 / 73,467 % |

Contrairement au CFNAI, la densité de parutions suffit à rendre 60 % **théoriquement** possible dans ce masque. Mais à fréquence, mois et jour de semaine égaux, 12 h et 24 h font moins que le témoin médian ; 48 h reste dans l’intervalle témoin (supports de 17 208 à 17 520 h). Le calendrier seul ne concentre donc pas démontrablement les erreurs. Tester des **valeurs d’époque** ou laisser la piste en attente, sans assimiler fenêtre à règle. Aucune valeur d’indice lue, pas de fit, réserve fermée.

Rejouer `python check.py <ADS_All_Vintages-zip.xlsx> <CUT_pre_2022.npz>`, à partir du classeur contenu dans [l’archive](../20261214_world_ads_vintage_archive/REPORT.md). Empreintes contrôlées.