# H1-658 FERRYDICTIONARY — seize mots repères et la distance temporelle

Le décodeur à prototypes temporels donne **55,702 %**, contre **55,659 %** pour les mêmes prototypes comparés sans distance temporelle, 55,683 % pour les huit masses seules, 55,683 % après permutation des deux groupes intermédiaires et **55,714 % CUT**. Face aux prototypes plats, +0,043 point, IC mensuel [−0,010 ; +0,096] ; face à CUT, −0,013 point, IC [−0,083 ; +0,055]. Rien d’établi. Brier 0,245638 ; le témoin plat 0,245634 fait légèrement mieux sans avantage directionnel.

Les 16 prototypes sont fixes, pas appris sur les cours. Les champs varient sur les 43 056 fenêtres ajustées, mais seulement 105 décisions changent entre les deux géométries. L’écart entre positions voisines et éloignées est vérifié sur des masses synthétiques, sans assimiler reconstruction et prédiction. Données Bitstamp pré-2022, mêmes 43 800 origines, réserve fermée.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ferrydictionary_h1.py exotic658/a`. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/ferrydictionary_h1.py).
