# D1-457 COTDIALECT

Le changement du positionnement CFTC, après la garde d'édition historique, choisit la lecture des corps ou des mèches. Sur 1 059 jours ajustables, il y a 155 éditions distinctes (pas 1 059 annonces). Le choix réel et celui de l'édition précédente diffèrent dans 558 jours (52,69 %). Le choix de canal change 89 décisions par rapport aux deux canaux pris ensemble.

BA : **53,868 %** pour la lecture guidée, 53,682 % en retardant l'édition, 54,046 % en utilisant les corps sans sélection, 53,512 % pour les mèches, 53,936 % pour les deux et 54,521 % pour TWIN. Écart vs les deux −0,068 point, IC95 apparié mois [−1,406 ; +1,290]. Contre TWIN −0,652 [−2,427 ; +0,983]. Brier 0,247624 ; les deux canaux donnent 0,247370. Changer la surface affine ce que lit le modèle mais n'établit aucun gain de direction.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/cotdialect_d1.py). Voir [D1-414](../20261208_s3r_d1_rotationcrowd/REPORT.md) pour la garde et la source. Plis mensuels, seuil et repli TWIN conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/cotdialect_d1.py daily457/a`, répéter avec `daily457/b`.
