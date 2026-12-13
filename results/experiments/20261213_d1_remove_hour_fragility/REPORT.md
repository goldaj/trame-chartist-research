# J+1 · La fragilité du signe évite des erreurs du signe naïf

[Protocole](PROTOCOL.md) gelé avant exécution. 727 TRAIN, 1 096 journées appariées, UTC. 456 fenêtres (41,6 %) ont au moins une heure dont le retrait inverse la direction. Le contrôle 00:00 et les deux tests de fixture passent. L'empreinte du préfixe et l'archive TWIN sont fixées en code. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python /chemin/vers/run.py`.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|
| TWIN | 55,103 % | — |
| Signe simple | 53,121 % | 28 / 49 |
| Signe après retrait de l’amplitude maximale | 53,146 % | 54 / 75 |
| Fragilité signée | 55,530 % | 21 / 16 |

Delta à TWIN **+0,427 point**, IC 95 % apparié mensuel [−0,662 ; +1,480] ; les cinq corrections nettes sont sur les hausses (16/11 ; non-hausses 5/5). Le token bat le signe simple (+2,409 points, [1,084 ; 3,669]) mais ce témoin dégrade TWIN. Il n'y a pas d'amélioration établie sur le repère ni de nouvelle validation indépendante. Pour une réplication, geler la règle, confronter à un témoin de même nombre de changements, et ne pas ajuster de seuil sur ces journées. Aucun prix publié ni accès à la réserve.
