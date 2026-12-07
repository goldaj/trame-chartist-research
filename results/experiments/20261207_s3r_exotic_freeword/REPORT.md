# H1-424 · FREEWORD : annulations symboliques sans gain directionnel

Même inventaire, résultats de lecture différents : `a b A B` reste intact, tandis que `a A b B` se vide. Une lettre annule son inverse seulement au sommet de la pile, contrairement à un comptage sans ordre. À partir de 15,98 symboles non nuls en moyenne, la réduction chronologique laisse **7,57 lettres** contre **8,05** sous permutation à inventaire exactement identique. 453 mots vides contre 407 sur 43 056 origines ajustables. Il s’agit d’une longueur réduite, pas d’une compression sans perte ni d’un score de prédiction du prochain symbole.

| Bras (43 800 origines) | Précision directionnelle équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Inventaire | 55,722 % | 0,245641 |
| Inventaire + pile chronologique | 55,633 % | 0,245628 |
| Inventaire + pile permutée | 55,625 % | 0,245666 |

Le vrai ordre raccourcit le mot, mais ne rend pas la **direction** plus prévisible : la pile modifie 898 décisions par rapport à CUT, baisse de 0,081 point, IC mensuel apparié [−0,230 ; +0,081] point. Contre le témoin permuté, seulement +0,009 point, IC [−0,174 ; +0,201]. L’inventaire simple n’est pas un remplacement démontré non plus. Le témoin préserve l’inventaire et casse l’ordre, pas la longueur du mot réduit : ne pas considérer l’écart de longueur comme preuve d’un effet directionnel.

Fixtures : collision d’inventaire, vide, annulations imbriquées, invariance au futur et à l’échelle. Deux agrégats et deux sorties privées identiques octet pour octet. [Code](../../../research/token_grammar/freeword_h1.py), [protocole](PROTOCOL.md), [métriques](metrics.json). Réserve fermée.