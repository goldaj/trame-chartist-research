# Un routeur plus réactif ne corrige pas mieux les erreurs

Prévisions historiques natives, menu de 7 branches H+1 et 5 J+1 après qualification, hors CUT/TWIN (vérifier les identifiants dans l'artefact). Le routeur est **libre de changer à toute origine**. Il ne voit que les résultats dont la clôture précède strictement l'origine. Sur 26 279 heures et 1 095 jours de MONITOR 2019–21 :

| Crédit calculé sur les désaccords | H+1 | J+1 |
|---|---:|---:|
| Repère CUT / TWIN | 55,964 % | 55,062 % |
| Majorité | 55,957 % | 55,318 % |
| Demi-vie 32 pas | 54,047 % | 52,182 % |
| Demi-vie 8 pas | 52,915 % | 51,024 % |
| 32 pas par signe du repère | 53,868 % | 53,710 % |
| Crédit 32 gelé à l'entrée de MONITOR | 55,807 % | 55,062 % |

Réduire la demi-vie 32→8 fait passer les changements de branche H+1 de 6 484 à 8 828 (J+1 : 310→413, repli inclus) et détériore le score sur les deux horizons. Pour 32 pas globaux, le différentiel apparié par mois est [−2,396 ; −1,477] points à H+1 et [−5,008 ; −0,955] à J+1. Cela réfute ce crédit court comme mécanisme de sélection sur ce lot, pas le droit de changer librement. Le menu rétrospectif donne 87,622 % / 85,892 % avec le bon choix connu d'avance ; ce n'est pas un score prédictif.

Fixture de disponibilité stricte et invariance du préfixe exécutées. Les résultats des modèles historiques sont archivés, la réception n'est pas indépendamment reconstruite ici. Aucun lot 2022–26, aucun résultat par origine publié. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_fading_disagreement_credit.py RACINE MANIFESTE.json SEUILS_NATIFS.json`. Aucun réglage après coup.
