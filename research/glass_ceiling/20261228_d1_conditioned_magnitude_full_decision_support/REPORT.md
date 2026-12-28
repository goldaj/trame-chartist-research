# Rang conditionnel J+1 : le contraste avec les alias horaires est net

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Certificat H1](../20261228_h1_conditioned_magnitude_full_decision_support/REPORT.md)

Les six tables apprises avant chaque fenêtre sont comparées à LAST du même signe, avec produits croisés exacts. Nombre de cellules **occupées** qui diffèrent :

| Bras | Avant 2015 | Avant 2016 | Avant 2017 | Avant 2018 | Avant 2019 | Avant 2020 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 0 | 0 | 0 | 0 | 0 | 0 |
| ALL | 1 | 3 | 2 | 2 | 2 | 2 |
| SAME | 2 | 3 | 4 | 2 | 2 | 2 |
| OPP | 1 | 3 | 2 | 4 | 3 | 3 |
| JOINT | 6 | 11 | 6 | 10 | 6 | 6 |
| ROT-SAME | 1 | 2 | 2 | 2 | 1 | 2 |
| ROT-OPP | 1 | 3 | 1 | 2 | 1 | 2 |
| LAG-SAME | 0 | 3 | 2 | 2 | 2 | 1 |
| COUNT | 3 | 4 | 2 | 3 | 2 | 2 |
| CONTRAST | 1 | 2 | 2 | 3 | 2 | 2 |

**53/54 couples enrichissement/ajustement changent au moins une cellule déjà vue**, contre seulement JOINT sur H1 (un des neuf enrichissements). Seul LAG-SAME avant 2015 est alias sur toutes les cellules occupées, mais diverge sur une nominale inconnue. Aucun enrichissement J1 n'est alias sur son alphabet entier dans les six fits. JOINT diffère de 6 à 11 des 18 cellules observées ; avant 2020 : six cellules, 910 des 2 887 origines TRAIN (31,52 %). COUNT 2 cellules, 439 (15,21 %). OPP 3 cellules, 1 631 (56,49 %). Les différences de décision sont réellement fréquentes dans les tables J1, mais le lot parent avait montré que cette fréquence ne se transforme pas en avantage transporté. Cela ne mesure pas une probabilité ni un gain de prévision. Il faut distinguer alias structurel H1 et changement directionnel instable J1.

4 096 fixtures, 564 comparaisons exactes de cellules, aucun tie, deux sorties identiques. Labels TRAIN seulement pour chaque pli ; mêmes données historiques bornées, aucun nouveau backtest, prix ou poids diffusé. Réserve fermée. Cet audit ne conclut pas sur la stabilité du marché ni tous les modèles.
