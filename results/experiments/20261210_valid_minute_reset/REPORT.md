# VALID — que change une remise à zéro sur les minutes sans volume ?

Sur 43 800 origines, **12 368** fenêtres contiennent au moins une minute de volume explicitement nul. La règle H1-1035 saute ces minutes : **521** de ses 3 730 clôtures ont un tel zéro dans le préfixe. Si l'on remet la pile à zéro au lieu de sauter le zéro, **370** anciennes clôtures disparaissent, **454** apparaissent, **27** avancent et **24** reculent : **875 changements (2,00 %)**. La hausse nette du nombre de clôtures est possible parce qu'un ancien résidu ne bloque plus les échanges formés après la remise à zéro.

Le phénomène est concentré dans les premières années : 136 clôtures perdues sur 713 en 2017 (19,07 %) contre 15 sur 789 en 2021 (1,90 %). Ce sont des zéros enregistrés, pas des trous comblés. Un futur essai avec entraînement plus long doit distinguer cette composition de liquidité de l'effet de la profondeur historique. Pas d'évaluation directionnelle ni d'ajustement nouveau.

Manifeste minute et heures UTC vérifiés, double rejeu à l'identique, réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_minute_reset.py`.
