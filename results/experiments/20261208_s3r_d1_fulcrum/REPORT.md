# D1-440 FULCRUM

Le préfixe choisit si le premier retour à zéro est cherché vers le haut ou vers le bas. L'inversion déplace toutes les frontières (1 706/1 706 fenêtres ajustées) mais le taux de fragments ouverts change aussi (28,55 % et 24,74 %) : le témoin n'isole pas parfaitement la durée. BA 52,648 %, contre inversion 53,529 %, coupe fixe 53,326 %, marges 53,893 % et TWIN 54,521 %. Écart vs TWIN −1,873 point, IC95 blocs mois [−3,486 ; −0,187] ; vs coupe fixe −0,678 [−1,864 ; +0,611]. Brier 0,248098 contre TWIN 0,247736. La règle change 158 décisions mais n'améliore pas la direction.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/fulcrum_d1.py). Corpus Bitstamp 2017–21 ; plis mensuels, seuil et repli du repère conservés. Comparaison exploratoire, réserve 2022–26 fermée. Les tests synthétiques et chronologiques passent. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis l'environnement du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fulcrum_d1.py daily440/a` ; répéter avec `daily440/b` et comparer les fichiers.
