# GRAM · PERSPECTRUM : fermer lorsque les six ordres deviennent possibles

On ouvre six lectures de la même phrase. Chaque lecture cherche un ordre distinct des trois lettres ; elle peut sauter des lettres mais pas changer leur ordre. Le dernier des six lecteurs à finir déclenche la frontière. Les lecteurs gloutons ont été comparés à l’énumération de tous les triplets sur tous les mots jusqu’à huit lettres.

Sur **59 049** fenêtres ternaires de 10 lettres, la règle ferme **14 994** fois (25,39 %). Le témoin à deux segments successifs couvrant tout l’alphabet ferme 31 212 fois. Il y a 1 680 fermetures de la règle sans fermeture du témoin et 17 898 cas inverses. Deux occurrences de chaque classe ne suffisent pas non plus : ABCABC couvre deux fois l’alphabet mais ne contient pas CBA ; ABACABA contient les six ordres en n’utilisant C qu’une fois. AAAAAABBCA et AAAABACABA partagent les mêmes comptes, longueur et extrémités, seule la seconde ferme.

Un pilote peut publier le délai séparant le premier et le dernier des six lecteurs, le champ d’avancement des lecteurs ouverts et les témoins sur une cible fixe. Ce test n’utilise aucun prix ni signal directionnel. Deux sorties identiques. Reproduction : `python research/trame_parallel/gram_perspectrum.py`.
