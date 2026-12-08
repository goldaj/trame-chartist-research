# D1-459 DRIFTSTITCH

Le préfixe fournit une tendance et une échelle ; les lettres sont des écarts dans la suite. Sur 1 706 fenêtres ajustables, soustraire la pente médiane change le type terminal dans 244 fenêtres (14,30 %) et 155 décisions par rapport à une pente nulle.

BA : **52,368 %** pour les écarts réels, 51,766 % avec préfixe du jour précédent, 51,436 % sans soustraire, 52,563 % marges seules et 54,521 % TWIN. Écart vs zéro +0,932 point, IC95 apparié mois [−0,218 ; +2,197] ; contre TWIN −2,152 [−4,116 ; −0,226]. Brier 0,248376, plus mauvais que celui des marges et TWIN. L'encodage change, mais retirer une pente courte n'aide pas la direction dans cet essai.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/driftstitch_d1.py). Plis mensuels, seuil et repli TWIN conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/driftstitch_d1.py daily459/a`, répéter avec `daily459/b`.
