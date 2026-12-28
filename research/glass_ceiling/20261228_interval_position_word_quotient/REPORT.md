# Quotient exact du mot de position et borne de rang
Protocole 47e17499b1f1812f3e172b42b889658e3e05a07c. **88 572 mots, 369 055 constructions de rang, 5 430 vérifications de cellules et support**, n de 1 à 10. Tous les contrôles passent ; aucune donnée de marché ni entraînement.

Écrire A=nombre de symboles dessus, B=dessous, I=n−A−B, S dernier symbole non intérieur. Si A+B=0, unique mot tout intérieur et S=1. Sinon, retirer I symboles intérieurs. Il reste A+B symboles binaires. Parmi ces derniers, S=2 impose une dernière lettre dessus, laissant A−1 dessus dans les A+B−1 premières positions ; multiplicité C(A+B−1,A−1). S=0 impose une dernière lettre dessous, donnant C(A+B−1,A). Les intérieurs sont réinsérés en C(n,I) positions. Si S=1 et A+B>0, multiplicité nulle.
 
Le nombre de cellules légales (A,B,S) vaut 1+2×n(n+1)/2 = 1+n(n+1) : pour S=2, A≥1, B≥0, A+B≤n, et symétriquement S=0. 
Pour la clôture actuelle c, chaque intervalle totalement en dessous implique une clôture passée strictement plus basse (compte A) ; chaque intervalle totalement au-dessus exclut une clôture passée plus basse (compte B). Le rang strict K satisfait donc **A ≤ K ≤ n−B**. Cette borne est optimale sans autre contrainte sur les bougies : pour c=2, prendre enveloppes [0,5;1], [1;3], [3;4] selon le symbole, puis choisir exactement K−A anciennes clôtures à 1 parmi les intérieures, le reste à 3. Ceci ne prouve pas l'atteignabilité conjointe dans une série de marché réelle ni avec des contraintes supplémentaires de continuité.

| n | mots | nominal A,B,S | états légaux | avec suffixe | avec rang | avec suffixe et rang |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 12 | 3 | 3 | 4 | 4 |
| 2 | 9 | 27 | 7 | 7 | 11 | 11 |
| 3 | 27 | 48 | 13 | 19 | 24 | 36 |
| 4 | 81 | 75 | 21 | 41 | 45 | 91 |
| 5 | 243 | 108 | 31 | 77 | 76 | 198 |
| 6 | 729 | 147 | 43 | 129 | 119 | 377 |
| 7 | 2187 | 192 | 57 | 201 | 176 | 660 |
| 8 | 6561 | 243 | 73 | 295 | 249 | 1075 |
| 9 | 19683 | 300 | 91 | 415 | 340 | 1664 |
| 10 | 59049 | 363 | 111 | 563 | 451 | 2463 |

**À n=8**, le champ A,B,S n'a que 73 cellules légales sur 243 (69,959 % impossibles), multiplicité maximale 336 mots. Le rang ajoute au plus 249 états au total, avec suffixe 1075. Ce sont des comptes avant ajout du dernier signe, qui peut restreindre encore le support. Les pseudo-comptes répartis sur tout l'alphabet nominal des essais H+1/J+1 mettent donc une partie de leur masse en cellules impossibles ; la correction du support doit être contrôlée indépendamment de la concentration du prior et de la capacité (pas un gain prouvé). Le rang ne contient pas forcément une information indépendante du mot de position. Aucun résultat de marché, pas de promotion, pas de retuning. Reproduction `node run.js`.
