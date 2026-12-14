# Réentrée H+1 : assez de cas, pas de concentration d’erreurs face au témoin

8 758 origines appariées en 2021, CUT local 53,808 %. Les plafonds ci-dessous supposent un arbitre qui connaît les résultats futurs et ne fait aucune mauvaise bascule.

| Seuil | Masque | Origines | Erreurs CUT dedans | Plafond sur tout le lot |
|---|---|---:|---:|---:|
| 10 pb | M1 | 4 058 | 1 882 | 75,307 % |
| 10 pb | M5 | 2 096 | 979 | 64,998 % |
| 25 pb | M1 | 1 578 | 739 | 62,256 % |
| 25 pb | M5 | 654 | 311 | 57,369 % |

Hors M5, M1 permet 903 ou 428 corrections théoriques (10 ou 25 pb), mais sur les seules heures 2021 de ce test, non des erreurs exclusives au pool complet. Avec 50 masques tirés dans les heures ayant touché les deux barrières, de taille égale par mois, l’intervalle empirique couvert par les quantiles 2,5 et 97,5 % est **74,90–75,56 %** à 10 pb et **61,80–62,48 %** à 25 pb. Les masques de réentrée restent à l’intérieur. Ils n’ont donc pas démontré de concentration particulière des erreurs au-delà du fait de toucher les deux barrières.

La valeur du signe ou du rythme de réentrée n’est pas évaluée ici. Pas de score de prévision, pas de seuil choisi après coup ; réserve fermée. Rejeu : copier l’[outil de lecture/émission VALID](../20261214_valid_two_barrier_reentry_market/valid_two_barrier_reentry_market.py) à côté du [script](h1_two_barrier_reentry_budget.py), puis lui passer les deux sources aux empreintes vérifiées. [Protocole](PROTOCOL.md) · [Mesures](metrics.json).