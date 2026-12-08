# D1-456 SUBWORDGAP

Le préfixe sélectionne un écart de 1h ou 3h dans les paires de lettres de la suite. Cette règle donne 44,78 % d'écarts courts, comme le témoin retardé, mais change 836 choix sur 1 706 (49,00 %). Face à l'écart fixe de deux heures, 110 décisions changent. Audit de structure : la moyenne des produits des signes vaut exactement deux fois la fréquence des égalités non nulles plus le taux de paires contenant zéro, moins un. Un des trois champs n'ajoute donc aucune information, même si sa colonne peut modifier la pénalité effective du modèle.

BA : **53,258 %** pour l'écart adaptatif, 53,131 % pour le retard, 53,800 % fixe, 53,877 % marges seules et 54,521 % pour TWIN. Écart vs fixe −0,542 point, IC95 apparié mois [−1,445 ; +0,381]. Contre TWIN −1,263 [−2,557 ; +0,080]. Brier 0,248103 contre 0,247972 fixe et 0,247736 TWIN. Aucun gain à partir de ce choix causal de liaisons.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/subwordgap_d1.py). Plis mensuels, seuil et repli TWIN conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/subwordgap_d1.py daily456/a`, répéter avec `daily456/b`.
