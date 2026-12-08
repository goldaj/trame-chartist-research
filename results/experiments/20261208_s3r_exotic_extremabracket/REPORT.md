# H1-682 EXTREMABRACKET : les minutes lèvent une partie de l'ambiguïté, sans gain directionnel

Les dernières 60 minutes closes avec deux minutes de garde sont divisées en six fenêtres de dix. On n'attribue un ordre haut/bas que si **toutes** les touches de l'un précèdent **toutes** les touches de l'autre. Contrairement à la première touche, cela met à zéro les retouches qui se chevauchent ; on ne déduit rien de l'ordre interne d'une bougie M1.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| Ordre certifié des touches | 55,638 % | 0,245602 |
| Ordre de la première touche | 55,593 % | 0,245635 |
| Minutes tournées dans chaque bloc | 55,512 % | 0,245585 |
| Champs OHLC seuls | 55,648 % | 0,245597 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 056 origines ajustables (43 800 au total), 10 429 des 258 336 blocs sont ambigus (4,04 %) contre 4 583 égalités pour la première touche. La règle stricte neutralise 5 846 signes sur lesquels la première touche tranche, et change 396 décisions. Elle change aussi 1 520 décisions face à CUT sans gain : écart −0,076 point, IC 95 % [−0,246 ; +0,118]. Le +0,045 point sur la première touche est non établi, et les champs OHLC simples font légèrement mieux. Cela valide une séparation entre ordre observé et choix conventionnel, pas un modèle plus précis.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/extremabracket_h1.py). Rejeu : `python research/token_grammar/extremabracket_h1.py exotic682/a` avec dépendances projet et BLAS mono-thread. Fixtures égalités, retouches, extrema invariants et futur modifié, deux replays privés exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués, CUT apparié. Aucun accès aux réserves ni marchés.
