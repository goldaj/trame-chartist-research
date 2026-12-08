# H1-680 ACCENTDEBT : transformer un retard rythmique en token n'améliore pas la direction

À chaque accent, le temps écoulé donne une attente pour l'accent suivant. Un silence prolongé reste ouvert et ne fabrique pas d'impulsion. Les témoins utilisent un intervalle fixe ou l'avant-dernier intervalle. Dans tous les bras, les véritables accents, leur signe et leur âge sont communs.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| Dernier intervalle attendu | 55,686 % | 0,24564249 |
| Intervalle fixe 4 h | 55,681 % | 0,24564661 |
| Avant-dernier intervalle | 55,706 % | 0,24565511 |
| Marges seules | 55,714 % | 0,24563571 |
| CUT intact | 55,714 % | 0,24564200 |

Le flux 2012–21 classe 11 639 accents en retard sur 29 856, contre 5 509 sur 29 857 avec intervalle fixe. Sur 43 800 origines, on observe 11 585 attentes dépassées contre 6 059 avec intervalle fixe et 357 décisions différentes. La direction gagne seulement +0,005 point face au témoin fixe, IC 95 % [−0,083 ; +0,087]. Face à CUT : −0,028 point [−0,120 ; +0,058]. Le contexte rythmique ne bat pas non plus les marges des mêmes accents.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/accentdebt_h1.py). Rejeu : `python research/token_grammar/accentdebt_h1.py exotic680/a` avec dépendances projet et BLAS mono-thread. Fixture avance/retard et perturbation future, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
