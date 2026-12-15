# H1 : la forme par rapport à la corde ne dépasse pas CUT

Sur les 17 520 heures 2020–21, l’aire relative à la corde et le signe de première excursion font **55,159 %**, contre **55,308 %** pour CUT. Le témoin à deux retours conventionnels fait 55,059 %, le même trajet tourné de 12 positions 54,982 %, le tronc commun 55,071 %. Tous partagent les mêmes heures et le même seuil. Le repère CUT global distinct reste 55,714 % sur 43 800.

| Variante | 2020 | 2021 | Brier groupé |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | 0,246232 |
| Tronc | 56,761 % | 53,404 % | 0,246328 |
| Retours usuels | 56,659 % | 53,484 % | 0,246293 |
| Corde | 56,925 % | 53,417 % | 0,246322 |
| Rotation | 56,583 % | 53,404 % | 0,246388 |

La corde change 376 décisions face à CUT (175 corrections, 201 dégradations ; IC mensuel de la différence [−0,396 ; +0,112] point), et 313 face aux retours usuels (IC [−0,097 ; +0,309]). Elle bat la rotation de +0,177 point sur 371 décisions différentes, mais l’IC [−0,030 ; +0,425] traverse zéro. Le gain de 2020 contre CUT (+0,094 point) s’inverse en 2021 (−0,390). **On détecte une différence de représentation, pas d’amélioration robuste.**

Données pré-2022, tranche dernière clôture t−2h, test de modification de la clôture t−1h sans effet. Trajet linéaire et translation testés ; la rotation conserve rendement total et longueur absolue. Un fil CPU, relecture identique au test H1 des rangs. Voir [protocole](PROTOCOL.md), [code et commande](check.py), [métriques et empreintes](metrics.json). Réserve fermée ; aucun prix ou résultat individuel. Rejouer depuis le même dossier d’entrées gelées via `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`.
