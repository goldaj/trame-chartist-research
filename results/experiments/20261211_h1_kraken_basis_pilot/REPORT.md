# Kraken H+1 : deux pentes de base sous CUT

[Protocole](PROTOCOL.md) fixé avant calcul. Apprentissage sur **1 848 heures**, puis **2 207 mêmes heures** après embargo en octobre–décembre 2021. Contrôle : 43 800 étiquettes CUT concordent avec les clôtures Bitstamp H1 ; inverser les labels MONITOR ne change aucune prévision.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| CUT | 56,09 % | 0,24743 | 0 / 0 |
| Paire de pentes | 54,18 % | 0,24878 | 161 / 207 |
| Dernier niveau | 53,87 % | 0,24897 | 171 / 224 |
| Pente globale | 53,25 % | 0,24877 | 159 / 226 |
| Table sans source | 53,21 % | 0,24864 | 180 / 249 |
| Paire retardée | 52,62 % | 0,25012 | 169 / 249 |

Paire contre CUT −1,91 point ; intervalle 95 % par blocs [−3,62 ; −0,09]. L’information fraîche fait mieux que le témoin retardé, mais **la règle testée détériore CUT** et légèrement le Brier. Pas de promotion ; ne pas retoucher les seuils sur ce lot. Le repère complet demeure 55,71 %. Le [pilote quotidien](../20261211_d1_kraken_basis_pilot/REPORT.md) est lui aussi négatif sur cette période historique.

[Code](run.py), [résultats agrégés et empreintes](results.json). Rejouer depuis la racine : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python results/experiments/20261211_h1_kraken_basis_pilot/run.py july aug-dec`, avec le [panneau qualifié](../20261211_h1_kraken_basis_panel/REPORT.md) et les entrées BTC habituelles. Aucune réserve ni résultat par cas publié.
