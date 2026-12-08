# H1-558 ORPHANCLOSE — résultat exploratoire

La dernière clôture ne rentre dans aucune des huit plages de référence dans **18 006/43 056 fenêtres (41,8 %)**. La rotation conserve exactement les deux fréquences de référence mais modifie les âges dans 38 761 mots, et change 115 décisions. Les âges provoquent 85 différences de décision face aux comptes seuls.

Précision équilibrée **55,627 %** contre 55,662 % avec les âges déphasés, 55,643 % comptes sans âge, 55,668 % marges et 55,714 % CUT. Écart vs comptes −0,016 point, IC95 [−0,046 ; +0,015], Brier 0,245606 contre 0,245604 comptes. La référence temporelle ajoute une description différente, pas un gain établi.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/orphanclose_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/orphanclose_h1.py exotic558/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `5134c80409ae79b02a134a39c1b4add85a2ee7d8f7544ce5b001115c5390a69f`. Aucun ordre.
