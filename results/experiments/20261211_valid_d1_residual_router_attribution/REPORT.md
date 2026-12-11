# VALID · Le correcteur J+1 inverse presque toujours dans le même sens

Sur **517** inversions, le routeur corrige **256** erreurs et en crée **261** : précision brute des corrections **49,52 %**, gain équilibré **−2,273 points**. **495** inversions, **95,74 %**, sont des « baisse → hausse » ; même dans ce groupe, **247** corrections pour **248** nouvelles erreurs. Seule 2018 contribue positivement. Ne pas utiliser cette période pour choisir le seuil.

Le seuil de risque brut confond bénéfice et fréquence des classes : 2018–21 ne doit pas servir à trouver un autre seuil. La prochaine politique doit tester sur des plis antérieurs un **gain équilibré net**, qui tient compte du sens de l’inversion et n’agit pas quand le gain n’est pas établi. Aucun réentraînement, deux lectures identiques et réserve fermée. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_residual_router_attribution.py) · [Métriques](metrics.json)
