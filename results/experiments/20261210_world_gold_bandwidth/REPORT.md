# WORLD · La plus petite des deux plages fixe l’incertitude du ratio

Pour le modèle des deux barres horaires non synchrones, la largeur logarithmique des intervalles incertains du haut et du bas du ratio vaut exactement **la plus petite des deux amplitudes** (BTC ou PAXG pris séparément). Vérifié sur **11 646** fenêtres ; PAXG fixe la largeur dans 10 914 cas (93,7 %). Largeur médiane de **35,2 pb**, 39,2 pb lorsque la barrière est ambiguë et 29,1 pb sinon. Pour encoder des seuils en or, passer directement deux limites et un masque d’incertitude est plus fidèle que fabriquer une seule mèche. Aucune conclusion de pouvoir prédictif.

Rejouer : `PYTHONPATH=. python research/trame_parallel/world_gold_bandwidth.py`. Deux sorties identiques. Données avant 2022 seulement, aucun prix ou cas publié.
