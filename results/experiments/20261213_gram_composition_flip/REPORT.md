# GRAM — Deux marchés peuvent monter et leur moyenne baisser

Pour des signaux A et B et un poids w sur A, décomposer exactement la variation de la moyenne `wA+(1−w)B` :

- **Mouvement interne** : `moyenne(w) × ΔA + (1−moyenne(w)) × ΔB`.
- **Composition** : `Δw × moyenne(A−B)`.

Dans les **5 625 transitions synthétiques** entre deux états, les deux marchés évoluent strictement dans le même sens 1 800 fois ; l'agrégat va dans l'autre sens **quatre fois** et reste immobile huit fois. Exemple : A va de −2 à −1 et B de +1 à +2, mais le poids de A passe de 25 % à 75 %. Variation interne +1, composition −1,5, total −0,5. Les fréquences dépendent de la grille, pas d'un corpus de marché. Ajouter les deux composantes reproduit toujours le total ; échanger les marchés ne modifie rien.

Sur les [deux transitions COT observées en 2018](../20261213_d1_cot_contract_units/REPORT.md), la première hausse agrégée de +6,37 points résulte d'un mouvement interne de +6,60 et d'une composition de −0,23 ; la seconde baisse de −1,76 combine −2,27 et +0,51. Pas de renversement dans ce tout petit lot. Ne pas traiter une arrivée/disparition de marché comme un poids arbitraire : la continuité d'univers fait partie du token, ainsi que l'heure de réception. Aucun score BTC.

[Protocole](PROTOCOL.md) · [Code](fixture.js), `node fixture.js`.
