# GRAM · BLOC-SANS-ISSUE

Quand on oublie l’ordre dans chaque bloc de quatre mouvements, le premier passage peut être vers le haut, vers le bas ou ne pas encore exister. **221/2 048** trajectoires ferment quand aucune permutation ne reste dans le couloir mais que les deux directions restent possibles. Le témoin qui coupe dès que les deux directions apparaissent ferme 399 fois ; 297 positions diffèrent. Par exemple `+−+− | −000 | 00−0` permet les deux premiers passages dès le premier bloc, mais un ordre compatible reste dans le couloir jusqu’au troisième. Les comptes et sommes de fin ne changent pas en réordonnant.

Rejouer : `node research/trame_parallel/gram_blockdead.js`. Deux sorties identiques et 16 cas contrôlés exhaustivement. Étape suivante : vérifier les ordres effectivement observés sur bougies minute closes, sans déduire une direction future de cette seule ambiguïté.
