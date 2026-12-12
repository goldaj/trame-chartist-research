# H+1 · La ponctuation des lobes dégrade le sens BTC dans ce pilote

[Protocole](PROTOCOL.md) · [Code](check.py). 43 822 labels TRAIN avant 2017 (embargo 24 h) et **43 800 origines** appariées à CUT, mêmes étiquettes et aucun rejet dans MONITOR. Les dates permettent exactement **60 mois UTC** de rééchantillonnage, et non le « 61+ » écrit avant calcul ; toute la cohorte prévue, aucune modification et aucun mois artificiel. Parser et contrôles de préfixe acceptés, CUT reproduit. 

| Bras | BA | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|
| CUT | 55,714 % | — |
| A · Retours/volatilité horaires | 53,238 % | 5 287 / 6 283 |
| B · A + dernier lobe simple | 51,758 % | 7 369 / 8 898 |
| C · B + ponctuation par phase | **51,225 %** | 8 084 / 9 878 |
| D · B + ponctuation retardée 24 h | 51,020 % | 7 925 / 9 798 |

C−B **−0,533 pt**, IC apparié mensuel 95 % **[−0,996 ; −0,088]** ; C−D **+0,205 pt [−0,279 ; +0,684]** ; C−CUT **−4,489 points [−5,201 ; −3,755]**. 3 980 appariements formés sur l'ensemble pré-2022, âge d'appariement ≤24 h à 35 053/43 800 origines (80,03 %), donc ce résultat n'est pas expliqué par une couverture minuscule. Un fort désaccord avec le repère n'implique pas que ce désaccord soit utile ; les changements ici apportent nettement plus d'erreurs que de corrections. Résultat pour cette représentation et cette tête, pas pour tout découpage par événements. Pas de promotion ni ajout au compteur historique.

Rejouer depuis la racine des données et du repère épinglés avec `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` (NumPy 2.3.5). Aucun prix, aucun modèle ou résultat par origine publié ; aucun accès à la réserve.