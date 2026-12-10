# GRAM · Le témoin doit rester le même sans une colonne
Pour un minimum unique i, noter m[j] le total d’une autre séparation j, et M[j] son poids maximal dans une colonne. La stabilité stricte au retrait de n'importe quelle colonne équivaut à **m[j] − M[j] > m[i]** pour tous les rivaux. Une colonne ne soutient jamais deux séparations 2+2 : les seuils de rang sont emboîtés. Retirer du rival au maximum ne réduit donc pas simultanément le minimum. Retirer du minimum ne rend pas le test plus difficile.

Avec trois colonnes en ternaire, le cas `000|102|022|120` a des masses 2,1,2. Quel que soit le retrait, un minimum strict subsiste, mais son identité change : la robustesse lâche n'est pas la stricte. En binaire k=4, les deux comptent 288 sur 20 832 violations ; en ternaire k=3, 864 sur 187 848 sont lâches et **aucune** stricte. Total exhaustif 596 977 mots, zéro désaccord pour le raccourci, deux rejeux identiques. La robustesse stricte ne peut pas couper à k≤3 : chacun des deux rivaux doit perdre au moins un support de colonne et rester supérieur au minimum, donc occuper au moins deux colonnes.

Pour un seul prolongement après H1-1074/D1-974, comparer à k≥4 la règle stricte, lâche et la frontière initiale, plus durée et masque identiques. Ce sont des variantes de la même grammaire. Aucun fit ni conclusion prédictive.

`node research/trame_parallel/gram_quartet_deletion.js`
