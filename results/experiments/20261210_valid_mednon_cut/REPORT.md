# VALID · Où la coupe des médianes modifie la direction

L’opposition stricte et son témoin de même durée ne diffèrent que sur **quatre directions parmi 1 826** avec le TRAIN long de D1-920. Toutes étaient justes avec la durée et deviennent fausses : deux sur les 45 origines avec coupe, deux sur les 1 781 sans coupe. Avec le TRAIN court, aucune direction ne diffère. Les deux erreurs hors coupe sont compatibles avec un changement des coefficients entraînés sur les marginales : retirer l'état de coupe à la prévision n'enlève pas l'effet de ces variables au moment de l’entraînement. C'est une attribution descriptive, pas un effet causal ni une nouvelle validation.

Deux audits identiques, contrôles UTC et conservation exacte de la cible, de TWIN et du seuil prior. Pas de nouvel ajustement, pas de réserve ni de cas publiés. Après avoir rejoué D1-920 : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_mednon_cut.py /tmp/trame-d1-920/private_predictions.npz`.
