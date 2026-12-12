# GRAM — Ajouter une mémoire par intersection change les frontières sans changer les observations

Sur **10 000** chemins synthétiques, l’intersection donne **10 968 frontières** contre **9 000** pour l’ancre fixe (+21,87 %). Les découpages coïncident pour 8 294 chemins; 1 684 en ont plus et aucun n’en a moins dans cette grille. Les 22 autres diffèrent à nombre de frontières égal. L’invariance aux suffixes et l’existence d’un témoin strict parmi les cotations du segment sont vérifiées pour les deux méthodes. 9 000/10 968 frontières (82,06 %) d’intersection sont aussi strictes relativement à la cotation précédente, contre 7 280/9 000 (80,89 %) en ancre fixe. Le résultat « jamais moins » est empirique sur la grille, pas revendiqué comme théorème.

Contre-exemple minimal au même découpage : [0,1], [0,0], [1,1]. L’intersection descend à [0,0] puis émet une hausse, l’ancre fixe [0,1] ne le fait pas. Limite du sens de la hausse : [0,0], [0,1], [1,1]. La hausse est forcée par rapport à la première cotation, pas par rapport à la précédente. Il s’agit d’un changement de segment déduit de l’élimination d’un niveau commun, pas d’une preuve de déplacement au dernier tick. Maintenir les deux codecs et prévoir un témoin causal de densité de frontière avant de les comparer sur un marché.

Reproduire : `node check.js`, sans dépendance. [Protocole](PROTOCOL.md). Aucun historique ni score BTC.
