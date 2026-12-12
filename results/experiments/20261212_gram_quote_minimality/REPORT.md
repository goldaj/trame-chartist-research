# GRAM — Le découpage assure le minimum de segments compatibles

**100 000 chemins** de cinq cotations, **1 600 000 découpages** vérifiés exhaustivement. La règle qui conserve l’intersection atteint toujours le minimum de segments possédant chacun au moins un niveau commun. L’ancre fixe utilise moins de segments en moyenne (2,200 contre 2,515), mais produit au moins un segment sans aucun niveau commun dans **23,922 % des chemins**. Sur les autres, son nombre de segments est également optimal dans la grille.

Preuve déterministe : le plus long préfixe dont l’intersection est non vide couvre au moins le premier segment de toute partition réalisable. Remplacer le début d’une partition optimale par ce préfixe élimine un ou plusieurs segments initiaux, et le reste d’un segment éventuellement coupé conserve un niveau commun par inclusion. Le suffixe peut donc être partitionné sans augmenter le nombre total. Répéter donne l’optimalité. L’algorithme en ligne ne connaît pas la longueur finale du préfixe ; au premier intervalle incompatible, il ferme le bloc au tick précédent et émet au tick courant. En backtest, la décision doit être datée au tick **courant**, sinon il y a fuite d’une observation.

Exemple : [0,0], [0,0], [1,2], [0,1], [2,2]. L’ancre fixe laisse les trois derniers ensemble, intersection vide. La version à intersection isole [2,2] au bon instant. « Niveau compatible » désigne un invariant de définition, pas un prix caché mesuré ni un gain de prévision. Avant marché, tester fréquence/âge des frontières sur mêmes origines et sur une source dont la réception est documentée.

Reproduction : `node check.js`, sans dépendances. [Protocole](PROTOCOL.md). Aucun historique ni score BTC.
