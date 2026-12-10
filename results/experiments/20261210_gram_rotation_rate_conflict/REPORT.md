# GRAM · Les mêmes comptes n’impliquent pas une horloge commune
Pour une voie binaire et des sommes préfixes S, l’existence d’une phase de plancher à pente α exige `max(Sᵢ−iα)−min(Sᵢ−iα)<1`. Éliminer la phase revient à intersecter pour chaque paire i<j les bornes ouvertes `(Sⱼ−Sᵢ−1)/(j−i) < α < (Sⱼ−Sᵢ+1)/(j−i)`, sur [0,1]. Le préfixe vide est inclus et les bornes sont mises à jour uniquement à l’arrivée d’un symbole. Deux voies ont chacune leur phase ; on ne leur impose que la même pente, pas le même décalage. Dès qu’une voie est incohérente, l’ajout de contraintes ne peut plus la rendre cohérente.

Les mots `00100100` et `10000001` ont deux uns et des pentes admissibles **(1/4,3/8)** et **(1/8,1/6)**. Le conflit sans égalité apparaît à 6 ; avec mêmes comptes il ferme à 8. Sur **65 536** paires de mots binaires de longueur huit, **2 302** ferment à comptes égaux contre 39 618 sans cette contrainte. Le calcul des pentes concorde avec le test direct d’de phase sur **215 040** évaluations à mi-pas entre toutes les bornes possibles ; aucun désaccord, deux rejeux identiques.

**Pour le pilote :** deux voies binaires (corps/volume) définies par médianes antérieures, arrêt au conflit à compte égal, témoins sans égalité, égalité seule et permutation de volume à même compte, plus durée et frontière appariées. Garder la distinction entre pente incompatible et périodicité exacte. Aucun fit ni prix.
 
`node research/trame_parallel/gram_rotation_rate_conflict.js`
