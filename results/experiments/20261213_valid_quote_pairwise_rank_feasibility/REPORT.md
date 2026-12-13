# VALID · Trois relations possibles séparément peuvent former un rang impossible

Sur **27 000** combinaisons synthétiques de fenêtres et rendements, en énumérant **2 187 000** trajectoires du numéraire, le témoin par paires autorise **89 736** classements stricts. **18 168 (20,25 %)** ne sont réalisables sur aucune trajectoire commune. Le problème apparaît dans 11 346 configurations. Aucun cycle parmi les relations garanties, et dans 2 640 configurations sans ordre strict réalisable, le témoin n'en invente pas un dans cette fixture. Il peut néanmoins ajouter des classements impossibles là où un autre classement est réalisable.

Exemple : A et B utilisent [0,1], C utilise [0,2], valeurs centrales **A=0, B=C=−1**. Le second incrément du numéraire vaut −1, 0 ou +1. A>B toujours ; A>C est possible séparément, tout comme C>B. Mais **A>C>B** exigerait un incrément strictement entre 0 et 1, absent de l'alphabet. L'ordre strict réalisable est A>B>C. Cet exemple est discret ; ne pas généraliser sa fréquence à un numéraire continu ou à des données réelles.

Pour un token-monde : conserver plusieurs rangs candidats seulement s'ils partagent une trajectoire admissible, ou ne publier que les relations garanties. Pas de marché, fit ni réserve et aucun score prédictif. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
