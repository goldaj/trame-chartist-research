# H1-958 · HALLMATCH
On ponctue quand chaque hausse du préfixe peut être associée à une baisse de taille voisine, proche dans le temps, et qui présente la même mèche dominante. Il s’agit d'une association bijective, sans interdire les paires croisées. Une simple égalité du nombre de hausses et de baisses ne suffit pas.

La règle ferme sur **6 887 des 43 800 origines** ; sans contrainte de mèche, sur 21 028 ; bilan des signes seul, sur 24 957. Score principal **55,725 %** contre **55,714 % CUT**, soit +0,011 point, IC [−0,029 ; +0,051], avec 82 décisions changées. Le Brier est 0,24563806 contre 0,24564200 (plus bas = meilleur). Aux mêmes 6 887 dates corrigibles, la tête sans contrainte de mèche donne **55,739 %**. Le bilan des signes seul atteint 55,724 % ; l'appariement ne démontre aucun gain sur ces contrôles.

Oracle par sous-ensembles sur 512 fixtures, source Bitstamp épinglée, réserve fermée, deux répétitions identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/hall_h1_958.py /tmp/hall958`.
