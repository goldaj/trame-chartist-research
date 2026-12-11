# VALID · Le dictionnaire retrouve souvent son état avant la fin de la fenêtre

Sur les mêmes origines historiques, **41 503/43 800 (94,76 %)** à H+1 et **1 669/1 826 (91,40 %)** à J+1 synchronisent les quatre états possibles. **799** et **32**, respectivement, ne synchronisent qu’au dernier pas : ils ne fournissent encore aucun mot contemporain après la synchronisation. **1 470** et **89** synchronisent sans aucun motif 00 dans la fenêtre ; l’automate fait mieux que ce marqueur simple.

À l’état certain, ne pas récupérer les tokens incertains d’avant la confirmation. À comparer ensuite : lecture après synchronisation, même quantité de données lue depuis un état initial arbitraire, et témoins de durée. Les pourcentages sont de la **couverture**, pas de la justesse directionnelle. Aucun fit ni réserve et deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_prefix_resync_market_support.py`.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).