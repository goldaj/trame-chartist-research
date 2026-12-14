# J+1 · Un expert faible monte le plafond oracle, sans mieux cibler que le hasard

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). TWIN local 56,696 % / 55,838 % sur 366/364 **origines** en 2020/21. Trois experts gelés, puis deux petits arbres pour tester la diversité : un utilise la corde, l’autre seulement la marge et le signe. Ces candidats ne sont pas chacun le meilleur modèle choisi après coup.

| Menu | Plafond 2020 | Plafond 2021 | Nouvelles réparations / nouveaux dommages hors menu |
|---|---:|---:|---|
| Trois experts | 64,010 % | 59,125 % | référence |
| + Arbre marge/signe seuls | 67,373 % | 62,154 % | 12/12 puis 11/9 |
| + Arbre avec corde | **69,024 %** | **64,096 %** | 19/22 puis 18/27 |

L’arbre avec corde franchit le seuil oracle 2021 en changeant **45 cas hors menu**, mais son gain pondéré de 4,972 points est **sous le placebo médian de 5,216 points** à même calendrier, signe TWIN et nombre de bascules. 59,13 % des placebos atteignent ou dépassent son apport. L’année 2020 donne aussi un apport sous la médiane. Utilisé seul, il perd face à TWIN (55,483 % puis 51,918 %). Le témoin sans contenu a moins de bascules et une meilleure performance seul ; son enrichissement est néanmoins assez ordinaire parmi les témoins (p empirique 33,54 % / 17,48 %). Ne pas promouvoir l’arm à corde du seul fait qu’il ajoute des bonnes réponses : **l’activation en ajoute plusieurs mauvaises**, et une bascule sans information apporte un plafond similaire.

Rejeu `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ OIL_NPZ CROSS_NPZ CROSS_RARE_NPZ`. Cohortes et hashes vérifiés, pas de réserve ni de cas individuel.
