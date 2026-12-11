# VALID · Le parseur rapide conserve exactement l’information du préfixe

**109 815 comparaisons** contre la référence qui ne lit que les messages avant le bord droit, sans divergence. Les 5 044 épisodes comptés dans ces fenêtres de test chevauchantes ne sont pas indépendants. Les tests à l’instant exact du bord et de l’expiration passent : une observation reçue à la limite ou plus tard n’est pas donnée au token. Deux sorties identiques. Ce contrôle différent de la relecture aux deux extrémités de février autorise à garder le pré-calcul rapide, sans valider le marché ni un score.

`python -m research.trame_parallel.valid_quote_refill_fast_prefix`. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_quote_refill_fast_prefix.py) · [Métriques](metrics.json).
