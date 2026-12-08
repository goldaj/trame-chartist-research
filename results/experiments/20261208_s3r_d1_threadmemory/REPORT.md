# D1-458 THREADMEMORY

Trois lectures successives et alignées des quatre mêmes tranches horaires. 26,42 % des positions ont une lettre qui réapparaît après un jour différent, et 24,22 % une même lettre non nulle sur trois jours. La fréquence moyenne de réapparition et celle des oppositions strictes coïncident ici ; le zéro n'apporte pas de séparation en pratique sur ce corpus. Tourner la lecture intermédiaire change 838 fenêtres ajustées (49,12 %), et les rôles changent 87 décisions face aux marges.

BA : **53,453 %** pour les retours alignés, 52,707 % après rotation, 53,037 % pour les marges, 53,783 % pour le seul jour récent et 54,521 % pour TWIN. Écart vs rotation +0,746 point, IC95 apparié mois [−0,213 ; +1,747], contre TWIN −1,068 [−2,797 ; +0,820]. Brier 0,248228 contre 0,247937 pour le jour récent et 0,247736 TWIN. Les réapparitions décrivent la séquence mais n'aident pas la direction dans cet essai.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/threadmemory_d1.py). Plis mensuels, seuil et repli TWIN conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/threadmemory_d1.py daily458/a`, répéter avec `daily458/b`.
