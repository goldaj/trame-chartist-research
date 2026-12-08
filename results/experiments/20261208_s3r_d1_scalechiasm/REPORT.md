# D1-467 SCALECHIASM — résultat exploratoire

Les 16 rendements horaires d'ETH/BTC et de BTC/USD peuvent être d'accord au niveau 4h mais pas à l'heure, ou l'inverse. Après contrôles de présence et d’ajustement, **389/605 jours** ont au moins un bloc où le produit des signes à 4h et la majorité horaire sont opposés. Le déphasage à mêmes marges change 598 mots. Le champ d’écart orienté prend le signe BTC/USD à 4h comme référence directionnelle.

Précision équilibrée **54,326 %** contre 53,885 % témoin tourné, 54,631 % marges et 54,521 % TWIN (1 826 origines, repli inclus). Écart vs TWIN −0,195 point, IC95 [−1,262 ; +0,853]. Brier nominal 0,246769 contre 0,247736 TWIN, non confirmé. Couverture 722 jours et 605 ajustables, sans preuve sur d'autres régimes. Les deux instruments ne constituent pas des observations indépendantes. Les marges font mieux en direction, donc pas de gain attribué au désaccord multi-échelles.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/scalechiasm_d1.py). Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/scalechiasm_d1.py daily467/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `aa54cfe12294a11f070a38076f178337686dced20b58ed71d558e18afc3abe76`. Réserve 2022–26 fermée, aucun ordre.
