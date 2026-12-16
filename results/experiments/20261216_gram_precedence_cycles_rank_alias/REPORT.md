# GRAM — Trois familles peuvent former un cycle que le rang moyen efface

On ajoute au token trois soldes d’ordre : pour A et B, nombre de paires A avant B moins nombre de paires B avant A ; idem B/C et C/A. Quand ils ont tous le même signe non nul, la majorité des précédences forme un cycle. Le rang moyen ou médian met les trois familles sur un seul axe et ne peut pas représenter un cycle par une relation d’ordre.

| Blocs à nombres égaux par famille | 3 chacun | 4 chacun |
|---|---:|---:|
| Mots exhaustifs | 1 680 | 34 650 |
| Cycles stricts | 30 (1,79 %) | 78 (0,23 %) |
| Au moins un duel à égalité | 0 | 10 326 |
| Cellules (première/dernière famille et sommes des positions) | 837 | 3 423 |
| Cellules contenant plusieurs états de cycle | 3 | 39 |

Dans `ABCCABBCA` et `ACBBACCBA`, les bords, les comptes et les sommes de positions par famille sont identiques. Les trois duels passent pourtant de `(+1,+1,+1)` à `(−1,−1,−1)`. Le contrôle par renversement inverse exactement les trois duels pour chaque mot. Les 430 920 préfixes comparés donnent la même réponse en calcul incrémental et par comptage direct. Une famille absente n’invente aucun duel.

**Décision :** ne pas ne garder que le drapeau « cycle strict ». Il est rare sur cette fixture, et la parité du nombre de paires détermine en partie la fréquence des égalités. Garder les soldes normalisés par le nombre de paires disponibles, la disponibilité et les égalités ; tester contre des rangs simples à budget comparable. Pour un token monde, regrouper les événements de timestamp identique sans les ordonner arbitrairement ; ici tous les pas sont ordonnés et unitaires. Aucun score marché ni conclusion prédictive.

[Protocole](PROTOCOL.md) · [Code](check.mjs) (`node check.mjs`) · [Agrégats](metrics.json).
