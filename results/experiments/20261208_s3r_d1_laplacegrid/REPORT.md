# D1-455 LAPLACEGRID

Décodeurs non linéaires sur exactement le même token de quatre ratios. Les 24 centres sont tous distincts dans chaque pli et proviennent uniquement de TRAIN. Le canal exponentiel de distance absolue change 106 décisions par rapport au décodeur direct.

BA : **53,885 %** pour Laplace, 53,749 % pour gaussien, 53,656 % pour distance non exponentiée, 52,868 % pour le modèle direct et 54,521 % pour TWIN. Écart Laplace−direct +1,017 point, IC95 apparié par mois [+0,057 ; +2,011], mais borne corrigée pour comparaisons −0,070. Contre TWIN, −0,636 [−1,841 ; +0,508]. Le modèle non linéaire améliore le témoin direct en score ponctuel sans établir un gain face au repère. Brier 0,247831, contre 0,247958 pour direct et 0,247736 TWIN.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/laplacegrid_d1.py). Plis mensuels, seuil et repli TWIN conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/laplacegrid_d1.py daily455/a`, répéter avec `daily455/b`.
