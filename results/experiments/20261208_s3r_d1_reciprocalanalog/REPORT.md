# D1-589 RECIPROCALANALOG : demander l'accord du voisin fait moins bien

Huit ratios, quatre blocs de quatre H1. On ne garde un analogue TRAIN parmi les 16 plus proches que si le cas évalué tombe aussi dans son rayon historique. Comparaison aux mêmes voisins sans filtre, rayons permutés, Ridge et TWIN.

| Bras | Direction J+1 équilibrée | Brier |
|---|---:|---:|
| Voisins réciproques | 51,734 % | 0,252611 |
| Rayons permutés | 52,785 % | 0,251113 |
| Seize voisins sans filtre | 52,946 % | 0,249758 |
| Ridge sur les huit ratios | 53,478 % | 0,247948 |
| TWIN intact | 54,521 % | 0,247736 |

Sur 1 706 jours ajustables (1 826 au total), le filtre ne garde que 16 413 analogues sur 27 296 (60,1 %), provoque 14 replis TWIN et change 348 décisions face aux seize voisins. Écart de direction face au voisinage simple : −1,212 point, IC 95 % apparié [−3,060 ; +0,556] ; face à TWIN −2,787 points [−5,375 ; −0,079]. Il ne bat pas non plus le rayon désynchronisé. Aucun gain établi.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/reciprocalanalog_d1.py). Rejeu : `python research/token_grammar/reciprocalanalog_d1.py daily589/a` avec dépendances projet et BLAS mono-thread. Fixtures duplicats, égalité, isolat, perturbation du futur et deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Aucun accès aux réserves ni marchés.
