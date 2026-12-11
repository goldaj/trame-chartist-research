# WORLD — Adjudications de notes à dix ans : TRAIN 2012–16

Deux rejeux identiques. L’extension fait passer TRAIN de 21 à **57 adjudications effectivement utilisées** (1 659 jours). MONITOR inchangé : 63 adjudications sur 1 764 jours appariés, et TWIN seul hors support, soit 1 826 origines au total.

La phase de réouverture donne **50,453 %** de précision équilibrée, contre 50,826 % avec l’entraînement court et **54,521 %** pour TWIN. Écart à TWIN −4,067 points, IC par mois [−5,999 ; −2,240]. Les témoins âge/statut (51,674 %), comparaison sans séparer les réouvertures (51,690 %) et retard (50,665 %) restent tous sous TWIN. Le Brier se dégrade également (0,248165 contre 0,247736). Davantage d’événements d’entraînement ne sauve pas ce signal ; pas de réglage supplémentaire sur ce lot.

Sources épinglées dans le [code](../../../research/trame_parallel/world_auction_10y_phase_long.py), commande `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/world_auction_10y_phase_long.py`. Test exploratoire ; réserve fermée.
