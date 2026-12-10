# VALID · Budget maximal des pavages et de la lettre récupérable

En maintenant CUT hors des fenêtres de coupe, même un oracle à l'intérieur des 363 pavages stricts plafonne à **56,092 %**. Le pavage libre (1 192) plafonne à **56,963 %** ; les 227 coupes effectivement retardées, à **55,939 %**. Après correction parfaite des pavages stricts, il faudrait encore changer correctement au moins 1 664 décisions hors masque pour atteindre 60 % : on ne peut pas faire de ce filtre un candidat H+1 autonome sous cette contrainte.

La lettre récupérable, plus fréquente, donne un plafond de 66,432 % (CUT seul : 55,714 %). L’union avec le pavage strict n’ajoute que 296 heures et +0,314 point de plafond. L’union avec le pavage libre donne 67,455 %. Pour atteindre 60 % dans le masque de la lettre seule, il faudrait capter **40,0 % de la masse d’erreurs corrigible**, nette des nouvelles erreurs et pondérée par classe ; ce n'est pas le score observé et rien n’établit que cette correction soit réalisable. Les ajustements réels précédents restent sous CUT.

Même protocole, mêmes 43 800 origines, sans nouvel ajustement ; les labels ne servent qu'à la borne descriptive. Aucun résultat par date, aucune réserve. Deux rejeux identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_tileparity_budget.py`.
