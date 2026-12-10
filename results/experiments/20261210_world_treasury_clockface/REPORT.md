# WORLD · Le pli des taux change avec l’axe des maturités

Sur 1 251 séances américaines, interpoler les notes à 2, 5 et 10 ans sur l’axe logarithmique plutôt que sur l’axe des années change **761** symboles du pli (60,8 %), dont **168** signes strictement opposés. Le témoin à maturités équidistantes change 517 symboles (42 oppositions). Les oppositions d’axe logarithmique sont concentrées en 2017 (43) et 2021 (125) ; le codage n’est donc pas transportable entre régimes par simple changement d’échelle. Le 5 ans et la bande de ±5 pb n’ont jamais changé. Ce ne sont ni des taux forward ni une prévision BTC ; l’horodatage de publication n’est pas évalué par ce test.

Rejouer : `PYTHONPATH=. python research/trame_parallel/world_treasury_clockface.py treasury_sources`. Fichiers Treasury 2017–21 épinglés par SHA, deux sorties identiques.
