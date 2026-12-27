# Token mondial · Quotient exact des transitions interchangeables

**Résultat mathématique, aucun fit marché.** 6 887 vérifications exhaustives (mots ordonnés et admissibilité nominale, n=1..6), PASS. [Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

Pour n actifs dont les signes ont une transition binaire, l'état ordonné comporte 4^n possibilités. Sous permutation des noms, deux états sont équivalents si et seulement si leurs effectifs n00,U,D,n11 sont égaux : une permutation peut apparier les membres de chaque classe de transition, et conserve les effectifs. Il existe C(n+3,3) compositions faibles de n en quatre parts, donc autant de classes exactes.

Posons C=U+n11 (nombre actuel de hausses), Δ=U−D (flux net), H=U+D (churn). L'inverse est U=(H+Δ)/2, D=(H−Δ)/2, n11=C−U, n00=n−C−D. Le triplet est légal si U,D sont entiers non négatifs, U≤C et D≤n−C. Ces conditions garantissent que les quatre parts sont non négatives et somment à n. Il y a donc bijection exacte entre le triplet légal et la matrice de transitions sous permutation : inutile de stocker [C,Δ,H] **et** [n00,U,D,n11] comme deux informations distinctes. Le couple (Δ,H) seul a C(n+2,2) classes (U,D≥0 et U+D≤n). Le couple (C,Δ) équivaut aux deux comptes successifs (n+1)^2, mais ne permet pas de retrouver churn dans tous les cas. C seul a n+1 états.

| Pairs n | Ordonné | Quotient exact | Flux seul | Deux comptes | Triplet nominal (avec impossibles) |
|---:|---:|---:|---:|---:|---:|
| 3 | 64 | 20 | 10 | 16 | 112 |
| 4 | 256 | 35 | 15 | 25 | 225 |
| 8 | 65 536 | 165 | 45 | 81 | 1377 |
| 16 | 4 294 967 296 | 969 | 153 | 289 | 9537 |

À 16 pairs, 4 294 967 296 états ordonnés deviennent 969 états de transitions anonymisées, ou 153 si on ne garde que flux net et churn. À trois pairs comme notre lot actuel, le triplet nominal ferait 112 états mais seulement 20 légaux ; le flux nominal 28, seulement 10 légaux. C'est une manière de construire un token multidimensionnel compact et de supprimer des alias/décodages impossibles avant l'apprentissage.

**Limite essentielle** : ce quotient conserve exactement ce qui est invariant par permutation des pairs, mais perd leur identité. Rien ne dit que les différents actifs ou le domaine macro ont un rôle interchangeable pour prédire BTC. Ajouter une information d'identité ou définir des groupes de pairs seulement si justifié avant TEST ; ne pas assimiler réduction de l'alphabet à gain directionnel. Le précédent test marché de flux n'a pas battu le compte simple. Aucun nouveau fit, aucune preuve que ce quotient prédise la direction.
