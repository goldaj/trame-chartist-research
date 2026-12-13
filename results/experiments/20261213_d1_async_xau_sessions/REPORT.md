# J+1 · Séparer les séances restaure le support, pas la performance

[Protocole](PROTOCOL.md) gelé avant exécution. Le dernier mot or distinct est une observation plus ancienne selon un âge explicite, **pas** un ratio BTC/or simultané. Autres contrôles : âge et calendrier communs, mot BTC récent, or retardé de 24 h. 152 dates TRAIN (**102** fragments or distincts), 122 MONITOR communes (**82** fragments distincts), seuil préalable franchi. Le contrôle 00:00 passe et les cibles natives coïncident avec la convention clôture→clôture sur le lot apparié. Les contrôles de causalité des fenêtres passent.

| Bras | BA sur les 122 mêmes jours | BA sur 1 826 jours (repli TWIN ailleurs) | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 53,978 % | 54,521 % | — |
| Calendrier, âge et signe BTC | 50,753 % | 54,283 % | 14 / 18 |
| Plus signe de la séance or | 49,866 % | 54,249 % | 11 / 16 |
| Plus signe or retardé de 24 h | 49,005 % | 54,207 % | 10 / 16 |

L’ajout de l’or face à son témoin sans signe or effectue six corrections pour sept erreurs supplémentaires (delta −0,034 point sur la cohorte pleine, IC mensuel 95 % [−0,461 ; +0,251]). Ce protocole gagne en couverture sur la règle stricte COIN-MASSE, mais la représentation est différente, et l'amélioration de support n'est pas un gain de prévision. Ne pas optimiser l'âge de 72 h sur ces dates. Pas de nouvelle validation indépendante, pas de réserve ni sorties par cas. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python /chemin/vers/run.py` dans une copie configurée avec les sources épinglées.
