# VALID · permutation de la tresse reconstruite modulo 2

Sur les trois vecteurs non nuls de la grille binaire, ordonnés `(0,1), (1,1), (1,0)`, A± échange les deux premiers et B± les deux derniers. La réduction modulo 2 réalise donc la permutation exacte, et l’ordre visible revient si et seulement si la matrice vaut I modulo 2. Il suffit de conserver la matrice pour ce test, **pas** pour les deux comptes nets : ceux-ci restent des gardes distinctes sur le mot écrit.

Vérifié sur **524 288 préfixes** : 101 888 retours visibles, **696 clôtures strictes identiques**. À ces clôtures la trace vaut 6 dans 668 cas, 18 dans 16, −2 dans 12 ; la norme de différence à I a huit valeurs. Elles ne sont pas la permutation et n’en sont pas toutes déductibles. Pas de nouvel ajustement ni de nouvelle performance. Deux rejeux identiques : `node research/trame_parallel/valid_braid_parity.js`.
