# D1-1185 · Avances optimales jusqu’à dix lettres à J+1

L’extension permet enfin d’ajuster : **50** fermetures TRAIN long (ancien 6/8 : 19), **86** fermetures MONITOR dont **53** à la nouvelle longueur 10. Le candidat obtient **54,105 %** contre **54,521 %** TWIN sur **1 826 jours**, soit −0,415 point (IC95 % mensuel [−1,574 ; +0,748]). Même score en masquant le zéro ou en l’interdisant ; durée seule 54,105 %, histogramme 54,165 %. Court 30 cas donc pas de fit, étendu 64 cas et 53,800 %. Aucun gain.

Extension de H1-1278/D1-1177, pas de nouveau mécanisme canonique. UTC trois dates et double replay identique. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/warp_ten_neutral_d1_1185.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/warp_ten_neutral_d1_1185.py). Réserve intacte.
