# VALID · Pourquoi une précision à peine au-dessus de 60 % prend du temps à confirmer

[Protocole](PROTOCOL.md) · [Code](check.py).

| Vrai rappel hypothétique | Premiers cas sur la grille (puissance ≥80 %) | Jours à H+1 sans perte ni dépendance | Jours à J+1 |
|---|---:|---:|---:|
| 61 % | 14 900 | 621 | 14 900 |
| 62 % | 3 800 | 159 | 3 800 |
| 65 % | 700 | 30 | 700 |

À exactement 60 %, la chance de conclure que la borne inférieure dépasse 60 % ne peut excéder 5 % pour ce test. Les tailles ne constituent ni des minima ni des promesses : le calcul suppose des classes équilibrées, des rappels égaux, et des décisions iid. Dans TRAME, au contraire, les observations se groupent dans les mêmes régimes ; la vraie borne se calculera par blocs sur un lot indépendant, sans modifier le modèle après ouverture. Un essai exploratoire à 60 % déclenche le gel et non l'annonce d'une réussite. Aucun nouveau backtest ni accès à la réserve.
