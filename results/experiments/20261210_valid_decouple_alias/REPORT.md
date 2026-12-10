# VALID · La garde DECOUPLE est redondante, par construction

Les deux versions de H1-971 avaient donné les mêmes probabilités. **Toute inversion stricte** d’un déterminant 2×2 lors de l’ajout d’une seule observation non nulle conserve les signes des deux majorités marginales ; ce n’est pas un hasard du marché.

Par symétrie des lignes et colonnes, l’ajout peut être dans la cellule a de la table (a,b;c,d). Le déterminant D devient D+d. Si D<0<D+d, les deux déterminants ont module strictement inférieur à d. Si la marge des lignes est nulle avant ou après, le déterminant à cet instant est un multiple de c+d : avec l’égalité a+b=c+d, il vaut (a−c)(c+d), et on remplace a par a+1 si l’égalité survient après l’ajout. La marge des colonnes nulle donne de même un multiple de b+d, via D=(a−b)(b+d). Comme c+d et b+d sont au moins d, aucune de ces égalités n’est possible. Une marge change d’une unité et ne peut pas inverser son signe sans rencontrer zéro : les deux gardes sont donc automatiquement satisfaites. Le résultat ne généralise pas aux mises à jour multiples ni aux passages par zéro.

Le test synthétique couvre **326 400** ajouts à déterminant initial non nul, dont **9 216** inversions strictes et zéro rejet. Contrôle : (0,1;1,1) → (1,1;1,1) entre dans l’état nul et perd les majorités. Aucun ajustement, cours ou nouvelle grammaire.

Rejouer : `python research/trame_parallel/valid_decouple_alias.py`.
