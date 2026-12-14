# J+1 — plus de passé ne stabilise pas les mots de records sur ce lot

Sur **727 mêmes jours 2020–21**, TWIN vaut **56,487 %**. Précision équilibrée pour trois entraînements chronologiquement antérieurs :

| TRAIN | Jours | Prix seul | + Quantités de records | + Ordre des records |
|---|---:|---:|---:|---:|
| 2016 seul | 364 | 56,541 % | 56,251 % | 55,371 % |
| 2013–2016, complet | 1 453 | 46,346 % | 47,986 % | 48,992 % |
| 2013–2016, 91 par année | 364 | 44,792 % | 45,168 % | 46,944 % |

Le long corpus apporte à la syntaxe +1,005 point par rapport aux quantités seules de ce corpus, mais l'IC95 % par mois couvre largement zéro [−3,606 ; +5,617]. Face à TWIN, la syntaxe du long corpus est en recul de 7,495 points (IC95 % [−11,988 ; −2,605]). Sous le même budget de 364 jours, mélanger les années anciennes ne récupère pas le score 2016 ; cela écarte une explication fondée sur le seul volume de données, sans identifier la cause ni généraliser à d’autres représentations. Le Brier de la syntaxe en corpus long reste à 0,25137, proche de 0,25142 en 2016 seul malgré la chute de précision équilibrée : les deux métriques ne racontent pas la même chose.

La reproduction du TRAIN 2016 est exacte. Vérifications UTC passées, originaux M1 et référence TWIN épinglés dans le [code](records_training_depth.py), dernier jour incomplet écarté et aucun label réservé. Un seul tirage témoin préspécifié ; aucune retouche de seuil pour récupérer le score. Ne pas conclure que « plus de données ne sert jamais » ; pour ce pipeline tester d’abord le transport entre cohortes plutôt que doubler le budget.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps python records_training_depth.py` dans le checkout de recherche.
