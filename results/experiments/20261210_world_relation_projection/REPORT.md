# WORLD · Prévoir si deux signes vont ensemble plutôt que chaque signe exact

On réutilise les marginales ternaires des prévisions gelées sur deux champs de marché. On somme les probabilités des paires qui mènent à la même relation : même sens, sens contraire, ou au moins un neutre. Cela n’exige pas de prévoir chacun des signes exactement.

- Au dernier mouvement H+1, BTC/ETH donne **3 316/6 549** exacts, sous la répétition de la dernière relation (**3 451**). BTC/or fait **3 100/6 549**, contre **2 952** pour la répétition.
- Sur la première rupture H+1, BTC/ETH atteint **3 409/6 549** contre **3 394** en combinant les signes les plus probables et **3 366** en répétant la relation. Sur BTC/or, les trois résultats diffèrent d’au plus trois cas.
- À J+1, les deux champs BTC/ETH donnent **149/273** exacts, contre **135 et 133** en répétant. BTC/or reste derrière la répétition sur les deux champs.

Les probabilités agrégées améliorent le Brier contre les témoins qui ne donnent qu’une classe certaine, comparaison qui favorise le modèle probabiliste et ne démontre pas à elle seule une meilleure calibration. Les petits gains de décision ne se répètent pas uniformément, et le découpage par relation ne représente ni le token monde complet, ni la direction du BTC. Aucun fit, deux relectures identiques, réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_relation_projection.py <archive_h1> <archive_d1>`.
