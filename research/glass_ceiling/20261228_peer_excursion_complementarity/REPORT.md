# Complémentarité COUNT / PEER-ORDER et routeur calibré

[Protocole préalable](PROTOCOL.md), `addb9e6f785937bd20f8de519009529dee114c1d`. Rejeu à l'identique du lot monde. CAL 2019 : 365 jours, 39 désaccords, COUNT 51,968 %, PEER 52,965 %. TEST 2020/21 : 731 jours (333/398 classes 0/1). Les deux experts REFIT reproduisent les BA précédentes à 1e-12. Fourchette FIXED : 355 TRAIN ; REFIT : 720 TRAIN ; routeurs appris sur CAL avec les deux experts FIXED, puis gelés. Chaque règle a une seule cellule admissible. Aucune sélection de règle dans TEST.

| Règle | FIXED BA | REFIT BA | Borne REFIT vs COUNT (pp) | Changements REFIT |
|---|---:|---:|---:|---:|
| COUNT | 59,011 % | 59,011 % | 0,000 | 0 |
| PEER | 58,070 % | 59,026 % | -2,547 | 135 |
| ROUTE-GLOBAL | 58,070 % | 59,026 % | -2,547 | 135 |
| ROUTE-COUNTSTATE | 58,824 % | 59,893 % | -0,765 | 72 |
| ROUTE-ORDERSTATE | 59,118 % | 59,118 % | -1,751 | 65 |
| ROUTE-JOINTSTATE | 58,824 % | 58,824 % | -1,736 | 41 |
| CAL-BEST | 58,070 % | 59,026 % | -2,547 | 135 |
| ORACLE-GLOBAL | 59,011 % | 59,026 % | -2,547 | 135 |
| ORACLE-COUNTSTATE | 59,305 % | 59,893 % | -0,765 | 72 |
| ORACLE-ORDERSTATE | 59,118 % | 59,501 % | -1,857 | 130 |
| ORACLE-JOINTSTATE | 59,305 % | 60,374 % | -0,172 | 55 |
| ORACLE-ORIGIN | 64,269 % | 68,295 % | 7,121 | 62 |

**Routeur pré-calibré le plus proche de 60 % : 59,893 % sur les 731 dates historiques** (COUNTSTATE REFIT, contre COUNT 59,011 %, +0,883 point, 72 choix modifiés, 36 réparations classe 0 et 36 dégradations classe 1). La somme réparations/dégradations est nulle mais la BA progresse du fait du poids des classes. Borne −0,765 point, et les mêmes règles sur experts FIXED donnent 58,824 %. Ce n'est pas une validation ; c'est un résultat exploratoire après réutilisation des périodes.

**Plafond non causal :** deux experts REFIT suffisent à atteindre 68,295 % si chaque bonne décision est connue ; sans réajustement expert, plafond 64,269 %. Cependant une règle constante par état COUNT/ORDER/JOIN, même en connaissant les réponses du TEST, ne dépasse pas respectivement 59,893/59,501/60,374 % avec REFIT ; avec FIXED même JOIN plafonne à 59,305 %. Le meilleur oracle JOINT REFIT n'est au-dessus de 60 % que rétrospectivement, et sa borne de gain est −0,172 pp. La règle causale JOINT appliquée avec la cellule apprise sur CAL retombe à 58,824 %. **L'identification de la bonne cellule au bon régime reste le goulot**, plutôt que la simple présence d'un deuxième expert. Il faut une autre information ou une stabilité de relation vérifiée. Ne pas retoucher les seuils sur ce lot.

4 fits experts, 4 routeurs CAL, 24 replays diagnostiques (14 causaux, 10 oracles dont certains identiques). Les bornes utilisent une graine de rejeu propre au diagnostic et sont descriptives, pas des IC post-sélection. [Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `564101ad47b238c7a15a10687b86f583acc09eb86c30e1ee01069216542f6340`. Sources natives déjà épinglées ; aucun prix, poids, prévision individuelle, ordre ni réserve 2022–26. TWIN gelé non apparié. Aucun résultat de confirmation indépendante ni promotion.
