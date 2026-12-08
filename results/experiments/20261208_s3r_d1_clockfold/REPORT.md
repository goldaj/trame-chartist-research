# D1-452 CLOCKFOLD

L'alternance de signe dans le préfixe décide si le découpage des huit heures suivantes est 3+5 ou 5+3. La coupe courte représente 59,73 % des 1 706 fenêtres, exactement autant pour le préfixe réel que retardé d'un jour, mais les découpages diffèrent sur 824 fenêtres (48,30 %). Contre la coupe fixe, 86 prévisions changent.

BA : **53,571 %** pour le vrai préfixe, 53,079 % pour le retard, 53,707 % pour 4+4 fixe, 53,953 % pour marges seules et 54,521 % pour TWIN. Écart vs fixe −0,136 point, IC95 blocs mois [−1,327 ; +1,014] ; contre TWIN −0,949 [−2,408 ; +0,573]. Brier 0,248019 contre 0,247949 en fixe et 0,247736 TWIN. Le découpage est bien distinct mais pas plus utile en prédiction.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/clockfold_d1.py). Plis mensuels, seuil et repli TWIN conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/clockfold_d1.py daily452/a`, répéter avec `daily452/b`.
