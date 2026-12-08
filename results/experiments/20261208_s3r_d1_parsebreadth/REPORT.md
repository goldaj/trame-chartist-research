# D1-472 PARSEBREADTH — résultat exploratoire

Parmi 85 découpages possibles en quatre sous-segments, **802/1 706 fenêtres** admettent au moins une alternance stricte, contre 27 pour la coupe fixe. Le témoin à histogramme identique donne 973 mots différents ; 119 décisions changent. La souplesse grammaticale améliore donc la couverture syntaxique, pas la direction dans cet essai.

Précision équilibrée **52,885 %** contre 51,944 % témoin tourné, 53,190 % fixe, 52,741 % marges et 54,521 % TWIN. Écart vs TWIN −1,636 point, IC95 [−3,075 ; −0,325]. Brier 0,247843 contre 0,247736 TWIN. Les coupes recensées à la fenêtre entièrement close ne sont pas un flux temps réel et ne réécrivent pas les tokens historiques : le mot est émis à l’origine et aucun découpage interne n'est présenté comme décision passée.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/parsebreadth_d1.py). Bitstamp BTC/USD, 1 826 origines, seuil et repli inchangés. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/parsebreadth_d1.py daily472/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `5abd9c4412bb1436d3a5cfbd1ecb6a90485c930d95e35a8d33635edecd9bb543`. Réserve 2022–26 fermée, aucun ordre.
