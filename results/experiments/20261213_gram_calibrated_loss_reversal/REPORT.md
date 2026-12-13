# GRAM — Une probabilité mieux notée ne choisit pas mieux le sens

Même population équilibrée, même seuil 0,5, aucun déplacement temporel, aucun ex æquo. Chaque score déclaré correspond exactement à la fréquence de l’événement dans son groupe.

| Lecteur synthétique | Précision équilibrée | Brier ↓ | Log-loss ↓ |
|---|---:|---:|---:|
| A, très précis sur une minorité et faible ailleurs | 59,80 % | **0,209420** | **0,594061** |
| B, signal modéré partout | **65,00 %** | 0,227500 | 0,647447 |

Les deux lecteurs sont parfaitement calibrés : un tri par Brier ou log-loss choisirait tout de même celui qui fait **5,20 points de moins** sur l'objectif directionnel. La différence vient de la répartition des confiances : une grande amélioration sur une minorité peut l'emporter dans les pertes probabilistes, sans une fraction suffisante de bonnes décisions. Dans une sélection TRAME, préspécifier la précision équilibrée comme contraste principal pour la direction, et conserver Brier/log-loss pour diagnostiquer séparément la qualité des probabilités. Ce contre-exemple ne dit pas quelle métrique explique à elle seule un échec historique.

[Protocole](PROTOCOL.md) · `python run.py` reproduit le tableau par fractions exactes hors logarithmes. Aucun marché.