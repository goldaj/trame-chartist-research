# H+1 · Le choc contigu ne bat ni CUT ni le témoin réordonné

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/4280ac7cdf7f8d426d9c50f1f20d57953cb61572) · [Code](check.py). 25 371 fenêtres TRAIN pré-2017, 43 800 fenêtres MONITOR 2017–2021, toutes appariées. Une longueur fixe de cinq minutes, marge de disponibilité de cinq minutes, formes causales. Les contrôles de trou et d’ajout de futur passent ; double rejeu identique.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|
| CUT | **55,714 %** | — |
| Statiques | 55,476 % | 689 / 754 |
| Marge seule | 55,439 % | 687 / 768 |
| Certificat seul | 55,512 % | 699 / 748 |
| Marge et certificat contigus | 55,481 % | 699 / 761 |
| Marge et certificat sur ordre témoin | 55,515 % | 713 / 760 |

Les deux certificats divergent sur **2 730 heures** (6,23 %). Ajouter le certificat à la marge corrige 124 décisions et en dégrade 105, soit +0,043 point (IC apparié mensuel [−0,018 ; +0,108]). Le contigu perd −0,033 point contre le témoin permuté ([−0,084 ; +0,020]) et −0,233 point contre CUT ([−0,405 ; −0,071]). L’ablation ne valide donc ni le gain de l’ordre, ni un dépassement du repère. Ne pas retoucher ici longueur ou coefficient. Pas de score confirmatoire, de cas publié ou d’accès à la réserve.

Rejeu depuis la copie munie du manifeste et des données gelées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`.
