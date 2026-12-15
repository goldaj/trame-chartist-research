# VALID · Le menu des quatre motifs ne dépasse pas un hasard de même budget

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Le [test J+1 apparié](../20261215_d1_edit_symmetry_paired/REPORT.md) a produit quatre bras initiaux/symétrisés, finaux/précoces. Ce rejeu garde les mêmes coefficients et activations. Un oracle, qui **connaît la réponse**, peut choisir librement une des quatre variantes ou TWIN à chaque date.

| Lot | Dates réparables / potentiellement dégradées | Plafond réel | Médiane des menus aléatoires de même budget | Placebos au moins aussi hauts |
|---|---:|---:|---:|---:|
| 2020 (366 jours) | 20 / 22 | 61,946 % | 63,774 % | 98,73 % |
| 2021 (364 jours) | 18 / 30 | 60,750 % | 62,668 % | 98,63 % |

L’égalité du budget conserve **mois, signe de TWIN et support utilisable par branche**, pas les bonnes réponses. Les variantes symétrisées couvrent des réparations uniques (5 terminales et 4 précoces en 2020, puis 5 et 6), mais le résultat ne dépasse pas un portefeuille de bascules arbitraires. À 60 %, il faudrait réparer **62.9 % / 84.7 %** du poids réparable si aucune erreur neuve n’était introduite. Les résultats sont des plafonds et ne justifient pas de poursuivre le réglage de ce menu sans nouveau signal de sélection.

Garde UTC exécuté. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix, cas ou accès à la réserve.
