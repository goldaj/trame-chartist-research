# D1-470 COUNTDOWN — résultat exploratoire

Sur 1 706 fenêtres ajustables, **881** présentent à la fois un choc de volume et un choc d'amplitude du corps. Le volume arrive le premier dans 239 cas, l'amplitude dans 244 et les deux dans la même bougie horaire dans 398. La simultanéité à H1 ne résout pas l’ordre intrahoraire. Le déphasage à mêmes fréquences modifie 758 mots ; ajouter la précédence change 55 décisions face aux marges.

Précision équilibrée **53,402 %** contre 53,427 % pour le témoin déphasé, 53,690 % marges et 54,521 % TWIN. Écart vs TWIN −1,118 point, IC95 [−2,840 ; +0,606]. Brier 0,248281 contre 0,247736 TWIN. La précédence descriptive n'apporte pas de gain attribuable dans cet essai.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/countdown_d1.py). Bitstamp BTC/USD, 1 826 origines, seuil et repli inchangés. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/countdown_d1.py daily470/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `4de3ec6de141bd727b2a60e569efc8c8739ccd01d3135e1f0bc2e6ad492f6511`. Réserve 2022–26 fermée, aucun ordre.
