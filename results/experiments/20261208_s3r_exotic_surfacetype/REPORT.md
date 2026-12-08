# H1-486 SURFACETYPE — transférer une grammaire entre deux formes de bougie
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/surfacetype_h1.py) · [Agrégats](metrics.json)

Les mots clos sont des séries de signes identiques. La grammaire est entraînée sur une forme de bougie terminale (corps dominant ou mèches dominantes) puis appliquée à l'autre forme. Les témoins utilisent le même nombre d'exemples. Sur 42 384 heures ajustables, 38,52 % ont un corps dominant ; la permutation change le nombre de mots dans 80,93 % des fenêtres. Comme un mot clos n'admet qu'un signe, son efficacité directionnelle et son signe sont redondants ici : quatre champs n'apportent pas quatre informations distinctes.

| Bras | Exactitude équilibrée BTC | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Syntaxe transférée | 55,428 % | 0,245642 | 1 309 |
| Syntaxe apprise localement | 55,530 % | 0,245662 | 944 |
| Transfert des marges seules | 55,466 % | 0,245636 | 1 206 |
| Transfert avec ordre permuté | 55,404 % | 0,245630 | 1 281 |
| CUT | 55,714 % | 0,245642 | 0 |

La prédiction auxiliaire du **signe du prochain corps** (ouverture à clôture) fait 53,64 % d'exactitude brute avec l'état de série, contre 51,33 % pour la classe majoritaire estimée dans le passé. Ce n'est pas le score équilibré de la cible BTC clôture à clôture. Sur celle-ci, la syntaxe transférée perd 0,286 point vs CUT, IC 95 % par mois [−0,439 ; −0,147] point. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/surfacetype_h1.py exotic486/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `c869c50f1543f65110d6e1dc338799206c352b1806fd9c16e83cce8c83dc7d40`, archive privée `39a635805866a944e9ac0ca9c2866915f883111bd9ba37a41d51d50bb58c1d02`.
