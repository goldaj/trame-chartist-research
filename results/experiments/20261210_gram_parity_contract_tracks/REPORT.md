# GRAM · La plupart des premiers triangles synthétiques mélangent les deux voies
Chaque paire saute un cran : ses deux extrêmes ont même indice modulo 2. Une seule voie ne peut contenir trois arêtes avant d’avoir vu quatre sommets de cette voie ; le premier canal apparaît à sept symboles, le second à huit. Une incohérence globale peut être constatée dès cinq symboles si les trois arêtes sont réparties sur les deux voies. Les signes sont fixés par le centre du triplet et ne changent pas après la première fermeture.
 
Sur 69 984 mots synthétiques de longueur sept, **5 664** fermetures exigent les deux voies et **816** ont déjà un triangle dans une voie (87,4 % croisées parmi toutes les coupes, mais **66,7 % à longueur sept seulement**). Les 4 032 fermetures à cinq ou six positions sont obligatoirement croisées. Ne pas prendre 87,4 % comme preuve d’une interaction : c’est en partie un effet de l’horloge. Les fixtures séparent 5 croisé et 7 simple ; deux rejeux identiques.
 
**Prochain test :** répartir les tokens par témoin « une seule voie / les deux » à frontière et durée fixées, comparer aux mêmes champs sans type, et vérifier séparément les longueurs où les deux classes ont un support réel. Un port H+1/J+1 ne change pas la cible et n’ouvre pas la réserve. Aucun ajustement dans cet audit.

`node research/trame_parallel/gram_parity_contract_tracks.js`
