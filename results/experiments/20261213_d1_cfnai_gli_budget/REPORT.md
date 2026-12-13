# J+1 · CFNAI et GLI : 44 erreurs supplémentaires exposées à 30 jours, pas de signal testé

Sur **1 826 jours**, les masques utilisent uniquement les dates de publication de [cinq CFNAI](../20261213_world_cfnai_live_vintage_chain/REPORT.md) et de [dix GLI](../20261213_d1_bis_liquidity_edition_scope/REPORT.md), activées à partir de minuit UTC le lendemain. Valeurs, sens et amplitudes macro non utilisés. Les pourcentages du tableau sont des **plafonds rétrospectifs**, avec correction de toutes les erreurs TWIN accessibles et aucun dommage.

| Durée fixe | CFNAI seul | GLI seul | Union | Erreurs accessibles au CFNAI mais pas au GLI |
|---|---:|---:|---:|---:|
| 7 j | 55,504 % | 56,283 % | 57,267 % | 18 |
| 30 j | 58,309 % | 62,038 % | **64,445 %** | **44** |

À 7 j, les dates sont disjointes (35 + 70 jours) mais le maximum est sous 60 %. À 30 j, il y a 45 jours en commun et 25 erreurs communes ; union de 399 jours et 180 erreurs. L’extension CFNAI ajoute 20 erreurs sur la classe non-hausse, 24 sur la hausse. À 30 j, il faudrait récupérer **55,2 %** du gain pondéré maximal de l’union pour atteindre 60 %, même sans créer d’erreur. Avec seulement les quatre révisions attestées, le plafond de l’union descend à **63,767 %** ; 32 erreurs distinctes sont exposées. Le repère réel reste **54,521 % TWIN**.

**Verdict :** la complémentarité de dates mérite d’être étudiée après élargissement et vérification des publications, pas de fit immédiat. Le résultat ne signifie ni indépendance des sources, ni mérite prédictif d’une fenêtre de 30 jours. Les cinq dates CFNAI se concentrent sur le même choc de 2020 et connaissent des changements méthodologiques. Pour une expérience ultérieure, comparer à un témoin qui garde la date et l’âge du signal, puis isoler l’effet des valeurs publiées.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux exécutions identiques, `OPENBLAS_NUM_THREADS=1 python run.py <TWIN>`. Réserve fermée ; aucun nouveau score réel.
