# D1-592 CANDLEPARLIAMENT : le vote des bougies crée des cycles, pas de signal directionnel

Les quatre blocs horaires sont classés séparément par corps, mèches et volume, puis les trois ordres votent sur chaque paire. Les cycles (A devant B, B devant C, C devant A) existent, contrairement au classement par somme des rangs. Les douze rangs communs sont présents dans tous les bras expérimentaux.

| Bras | Direction J+1 équilibrée | Brier |
|---|---:|---:|
| Majorité alignée | 52,097 % | 0,248742 |
| Volume décalé dans la fenêtre | 52,588 % | 0,248700 |
| Somme des rangs, ordre transitif | 52,216 % | 0,248560 |
| Rangs seuls | 52,419 % | 0,248666 |
| TWIN intact | 54,521 % | 0,247736 |

Un cycle apparaît sur 282 des 1 706 jours ajustables (16,5 %), contre 255 avec volume tourné. Le vote change 77 décisions face à l'ordre transitif sans le battre : −0,119 point, IC 95 % apparié [−0,894 ; +0,675]. Face à TWIN : −2,424 points [−4,002 ; −0,897] sur les 1 826 jours. Les cycles ne se convertissent donc pas ici en gain prédictif.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/candleparliament_d1.py). Rejeu : `python research/token_grammar/candleparliament_d1.py daily592/a` avec dépendances projet et BLAS mono-thread. Fixtures de cycle, égalités et perturbation future ; deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Aucun accès aux réserves ni marchés.
