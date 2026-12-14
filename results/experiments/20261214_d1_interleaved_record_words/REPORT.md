# J+1 — ordre des records intrajournaliers

Les mots ayant le même nombre de nouveaux hauts et bas peuvent différer par l’ordre des records. La fixture confirme cette distinction (une contre trois alternances), mais **la distinction n’améliore pas la prédiction du jour suivant** sur ce lot.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN apparié | 56,487 % | — |
| Prix seul | 56,541 % | 0,251008 |
| Prix + quantités de records | 56,251 % | 0,251265 |
| Prix + quantités + syntaxe | 55,371 % | 0,251423 |

L’ajout de la syntaxe renverse 32 décisions par rapport au témoin à quantités seules : −0,880 point (IC95 % par mois [−2,353 ; +0,659] points). Face à TWIN : −1,115 point (IC95 % [−5,586 ; +3,805]). Pas de gain retenu ; on ne retourne pas la polarité selon ce résultat.

TRAIN 2016, 364 journées ; MONITOR strictement apparié (364 en 2020, 363 en 2021). Minute d’ouverture + 60 s ; la fenêtre de caractéristiques s’arrête à 23 h UTC pour une origine au minuit suivant. Le précontrôle UTC local a réussi sur trois journées tests. Limite : la variation par heure est close/open et ignore les écarts entre deux heures ; les mots sont recomposés uniquement après fermeture de la fenêtre. La réserve n’est pas ouverte, et aucun prix ni prévision par date n’est publié.

Commande dans le checkout de recherche : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps python interleaved_records.py`. Données et TWIN épinglés dans le [code](interleaved_records.py).
