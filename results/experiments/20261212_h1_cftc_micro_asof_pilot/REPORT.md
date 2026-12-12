# H+1 : le pilote CME Bitcoin/Micro reste sous CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Horloge et niveaux attestés](../20261212_h1_cftc_micro_vintages_verified/REPORT.md). **720 heures de 15 éditions TRAIN**, puis **816 heures des 17 mêmes éditions de suivi** pour tous les bras. À chaque édition, seules les premières 48 heures après le minuit UTC conservateur sont analysées.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | 57,353 % | 0,247584 | 0 / 0 |
| Intercept seul | 57,353 % | 0,247581 | 0 / 0 |
| Contrat standard seul | 56,373 % | 0,247537 | 2 / 10 |
| Total en équivalent BTC | 56,495 % | 0,247525 | 3 / 10 |
| Total brut en lots | 56,127 % | 0,247772 | 7 / 17 |
| Standard et part du micro | 55,637 % | 0,247521 | 11 / 25 |
| Standard et part du micro retardés d'une édition | 56,863 % | 0,247517 | 1 / 5 |

Contre CUT, l’équivalent BTC perd 0,858 point (IC apparié sur éditions [−1,716 ; −0,127]). Le retard ne fait pas mieux que CUT et le bras contemporain fait pire que lui. Aucun retenu. Sur les **43 800 heures** de référence, un oracle corrigeant parfaitement les **670 erreurs** des 1 536 heures couvertes plafonne à **57,246 %** : la fenêtre ne suffit pas pour 60 %, même avec la réponse. Ce plafond ne vaut pas pour des signaux nouveaux hors fenêtre.

Le code contrôle les clôtures Bitstamp, protège les étiquettes MONITOR de l'ajustement et épingle la réponse de l'API décrite dans [le collecteur](../20261212_d1_cftc_micro_api_reconciliation/check.py). Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_cftc_micro_asof_pilot/check.py MANIFESTE JSON_LOCAL`. Pas d'ordre, pas d'achat, réserve toujours fermée, aucun prix ou choix par origine publié.
