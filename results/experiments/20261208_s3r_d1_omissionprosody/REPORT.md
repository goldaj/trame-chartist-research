# D1-515 · OMISSIONPROSODY

Dans une fenêtre H1 de seize bougies closes, indiquer quelles sous-phrases de quatre heures changeraient le sens total si elles étaient retirées. La fixture fait changer la position sensible sans changer les signes des clauses, le sens ou le nombre de basculements. Témoin : même nombre de basculements, décalage selon le premier signe, donc pas une simple permutation constante équivalente pour Ridge.

**52,156 %**, sous TWIN 54,521 %, marges 52,893 % et proche du témoin 52,105 %. Écarts appariés par blocs mensuels : vs TWIN −2,364 points, IC95 [−4,561 ; −0,365] ; vs témoin +0,051 point, [−0,942 ; +1,116]. Parmi 1 706 jours ajustables, 887 (52 %) ont une clause sensible, 406 mots changent avec le témoin et 81 décisions changent. Le codage n’améliore pas la prédiction, ni le Brier.

Bitstamp H1 et archive TWIN épinglés dans les métriques. Aucune réserve ouverte. Fixture causale et deux sorties identiques (agrégats et archives privées). Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.omissionprosody_d1 daily515/a`.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/omissionprosody_d1.py)
