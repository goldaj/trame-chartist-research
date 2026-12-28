# Collision J+1 : les cellules de changement traversent les époques, mais rarement leur orientation

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 2 902 origines TRAIN avant 2020, quatre blocs de 711/730/731/730 origines ; 13 552 contrôles exacts entiers. Comparaison au certificat H1 : 0/20 cellules divergentes vues traversaient ses quatre trimestres. Ici, LAST change lui-même d'orientation : persistance 2012–13, inversion 2014–15, persistance 2016–17, inversion 2018–19. TRAIN complet : inversion. Il est donc essentiel de distinguer stabilité absolue de la direction et stabilité relative à la règle locale.

| Bras | Divergentes vues | Vues aux quatre blocs | Absolue stable | Relative stable | Absolue stable, ≥5/classe/bloc | LOO absolue/relative |
|---|---:|---:|---:|---:|---:|---:|---:|
| DIRECTED | 13 | 7 | 1 | 1 | 0 | 5/1 |
| UNDIRECTED | 17 | 8 | 0 | 1 | 0 | 4/1 |
| VERTEX | 7 | 5 | 0 | 0 | 0 | 2/0 |
| FIX4 | 4 | 4 | 1 | 0 | 1 | 3/0 |
| CLOCK-LAG | 16 | 11 | 1 | 0 | 1 | 5/0 |
| TOKEN-LAG | 14 | 9 | 1 | 1 | 1 | 5/0 |

**44/71** cellules-bras divergentes vues sont présentes dans les quatre époques, contrairement au H1. Seulement quatre gardent leur direction absolue, trois leur opposition à LAST local. Le filtre absolu avec support minimum conserve 1 cellule FIX4, 1 CLOCK-LAG, 1 TOKEN-LAG, touchant respectivement 402/230/230 origines du TRAIN complet (elles ne sont pas indépendantes et peuvent se recouvrir). DIRECTED couvre 1 094 origines divergentes mais seulement 47 dans sa cellule absolument stable et 78 dans celle relativement stable ; aucune ne passe le minimum absolu. LOO laisse beaucoup plus de cellules absolument stables, mais ses fits se recouvrent ; seulement deux cellules relativement stables. La présence de changement n'est pas le problème principal ici, c'est sa dépendance à l'époque et à l'orientation de référence. Nous n'avons pas prouvé un gain en filtrant par ces critères : ils sont diagnostics et requièrent un test indépendant.

Pas de score DEV recalculé, pas de nouveau backtest, pas de promotion ni réserve ouverte. Toutes les métriques sont agrégées.
