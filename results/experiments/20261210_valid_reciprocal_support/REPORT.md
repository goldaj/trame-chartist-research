# VALID · La réciprocité déplace les erreurs à J+1

Avec le TRAIN long, par rapport à TWIN, la règle inverse gagne **17 bonnes prédictions de hausse** nettes, mais perd **18 bonnes prédictions de baisse**. Comme la cohorte contient 983 hausses et 843 baisses, l’écart équilibré est de −0,203 point. L’avantage descriptif de +0,907 point contre le découpage direct provient lui aussi des hausses (+19, contre −1 baisse) et disparaît avec le TRAIN court (−0,034 point). À H+1, face à CUT, la version longue perd sur les deux classes (−36 baisses, −5 hausses). Rien ne justifie de sélectionner un régime à partir de ces résultats.

Rejouer les deux rapports [H1-982](../20261210_s3r_exotic_meshrecip/REPORT.md) et [D1-894](../20261210_s3r_d1_meshrecip/REPORT.md), puis `PYTHONPATH=. python research/trame_parallel/valid_reciprocal_support.py <H1/private_predictions.npz> <D1/private_predictions.npz>`. SHA et agrégats seulement ; deux sorties identiques.
