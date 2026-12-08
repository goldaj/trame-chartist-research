# D1-527 · SYNTHETICMONTH

Témoin exotique : une horloge purement synthétique de 29,53 jours choisit la phase de découpage du jour. Elle n’est pas synchronisée à une éphéméride et le test ne porte pas sur un effet de la Lune. Fixer la phase avant la première bougie est causal ; les fragments de bord ne sont pas circulaires. Rotation du sinus et du cosinus seuls : même prédiction à 1,11e−16 près (un alias, pas un modèle différent).

**53,131 % contre 53,114 % avec coupe fixe** et **54,521 % TWIN**. Les horloges de 27 et 31 jours donnent 52,461 % et 52,851 %. La coupe dynamique change 1 284 mots sur 1 706 ajustements et 115 décisions contre coupe fixe ; son écart de +0,017 point a un intervalle [−0,985 ; +1,042]. La forme prix seule est aussi meilleure (53,359 %). Ni l’horloge ni sa règle de décision n’apportent de gain établi.

Causalité, symétrie du modèle, deux replays identiques ; prédictions individuelles privées, réserve fermée. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.syntheticmonth_d1 daily527/a`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/syntheticmonth_d1.py)
