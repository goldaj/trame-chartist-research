# VALID — Là où le désaccord déplacement/vitesse échoue

Deux relectures indépendantes de la construction GRAM, vérifiant la formule des noyaux temporels sur **90 626 mises à jour à score inchangé**. Parmi les 58 806 transitions orientées (29 403 préfixes distincts), 2 078 perdent le recouvrement sans changer les deux scores optimaux. Dans **1 704** cas les deux noyaux deviennent vides, dans **272** seul celui du déplacement disparaît et dans **102** seul celui de la vitesse disparaît. **Zéro** conserve deux noyaux non vides. Les 1 952 pertes où un score bouge sont exclues par le protocole fixé.

La règle n’échoue donc pas parce que la perte de recouvrement serait rare, mais parce qu’elle exige deux noyaux qui survivent. À score égal, les nouveaux intervalles optimaux finissent au dernier pas ; ils ne changent que la borne gauche du noyau, à droite ou égale à son niveau précédent. `012020` et `0002200` donnent des exemples de disparition du déplacement ou de la vitesse seuls. Si l’on poursuit, la disparition d’exactement un noyau constitue une nouvelle hypothèse, à traiter symétriquement pour les deux lecteurs et à geler avant tout marché. Ce n’est pas une preuve d’impossibilité au-delà des alphabets et longueurs testés. Aucun ajustement.

Reproduction : `node research/trame_parallel/valid_silent_slope_tie_attr.js`.
