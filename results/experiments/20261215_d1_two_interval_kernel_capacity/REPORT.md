# D1 — Un décodeur à noyau ne sauve pas le token des deux plages

| Précision directionnelle équilibrée | 2018–19 (730 j) | 2020–21 (731 j) |
|---|---:|---:|
| TWIN | **51,32 %** | **56,32 %** |
| Logistic tronc / token complet | 48,62 / 47,46 % | 53,07 / 51,99 % |
| Noyau tronc / token complet | 47,99 / 46,67 % | 49,25 / 50,81 % |

Les scores logistiques du pilote sont reproduits. Plus de souplesse ne donne aucun gain répliqué et dégrade nettement le Brier : 0,3052/0,2944 pour le noyau complet, contre 0,2580/0,2594 pour le modèle complet linéaire. Sur le lot récent, le noyau complet ne bat pas TWIN (−5,51 points, IC [−10,02 ; −0,88]). Sous la même régression à noyau, ajouter le token modifie le score dans les deux sens selon le lot, avec intervalles contenant zéro. Ce résultat porte sur un noyau et une pénalité fixés, pas sur tous les modèles non linéaires.

Chronologie et support inchangés. Contrôles de symétrie du noyau et des scores reproduits réussis. Temps par bras descriptif (0,0012 à 0,0132 s mesurés dans le calcul ajustement et inférence, mono-fil, hors lecture du corpus). Aucun accès à la réserve ni réglage après résultats. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
