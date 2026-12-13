# H+1 · Le joint partiel ne donne pas assez d’occasions seul

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/commit/57702738d508b24f8cbb07418e2aa9694dcb2b8b) · [Code](check.py). 8 760 heures CUT en 2021, 8 756 avec deux heures de minutes entièrement closes à marge de cinq minutes. Quartiles appliqués d’après les 60 closes précédentes, jamais d’après la fenêtre du token ; les tests de suffixe et de trou passent. Deux rejeux identiques.

- Joint partiel : **444** (5,07 %), première frontière médiane à la 11e minute. Permuter le volume en gardant les mêmes quantiles et mêmes comptes : **867** (9,90 %). Seulement 91 origines communes, dont 79 avec un vrai déplacement de première frontière.
- Joint intégral : **4 041** (46,13 %). Ce chiffre descriptif n’en fait pas un témoin apparié au joint partiel ; leurs opportunités sont très différentes.
- Parmi les 444 occasions réelles, CUT se trompe sur **224** (dont **179** hors du masque permuté). Même si toutes étaient corrigées et aucune bonne réponse n’était changée, la précision équilibrée passerait de **53,807 %** à au plus **56,365 %** sur ce lot.

C’est un plafond oracle de ce **masque**, pas un score ni une sélection sur les étiquettes. Il n’exclut pas un usage de l’état non fermé ou un autre alphabet ; il indique que cette seule règle de fermeture, à ce pas, ne suffit pas à 60 % en 2021. Pas d’ajustement, pas de prix/cas, réserve fermée.
