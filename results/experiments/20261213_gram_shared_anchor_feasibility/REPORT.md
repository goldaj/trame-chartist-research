# GRAM — trois signes possibles isolément, mais incompatibles ensemble

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur **343** triplets synthétiques, chaque signe de `+−+` est possible séparément dans tous les cas, mais les trois ne sont compatibles ensemble que dans **303** cas (88,34 %). Il reste **13** cas qui touchent zéro au mieux, et **27** où l'une des inégalités est forcément violée même sous les erreurs favorables. Le motif inverse a exactement les mêmes comptes par symétrie.

Exemple : résidus **−1,5 / +1,5 / −1,5**. Même avec l'erreur intérieure maximale favorable, les signes positifs exigent que la droite d'erreur soit sous −0,5 aux deux bords ; le signe négatif au milieu exige qu'elle soit au-dessus de +0,5. Impossible pour la même droite. La fixture retrouve une marge maximale de −0,5 exactement.

Les deux erreurs d’ancrage sont communes : après choix des erreurs intérieures favorables, le maximum du minimum de trois fonctions affines se trouve à un sommet du découpage de la boîte par leurs lignes d’égalité. Ce test ne déclare pas les 303 motifs robustes : il établit seulement leur non-impossibilité. **Aucun** n'est robuste sur cette grille, choisie à l'intérieur du seuil de deux unités ; une fixture hors grille vérifie le cas strictement robuste. Deux replays rationnels exacts, aucun prix ou score ; le résultat BONDNOTCH sur marché n’est pas modifié.