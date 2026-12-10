# GRAM — quand une égalité de dominance dépend des ex æquo

Deux identités exactes. Avec P signes positifs et N négatifs, le bilan de dominance vaut **2 × somme des rangs moyens positifs − P(P+N+1)**. Si T paires de signes opposés partagent une amplitude, départager chaque groupe donne des bornes **bilan − T** et **bilan + T** ; chaque borne est atteinte en faisant passer toutes les hausses avant ou après les baisses de même amplitude. Une égalité du bilan reste donc égale sous tous ces départages si et seulement si **T = 0**. Sans ex æquo et si P et N sont impairs, il y a un nombre impair de comparaisons ±1, donc aucun retour exact à zéro.

Vérifié sur **5 764 801 préfixes** de **823 543 mots** synthétiques : **29 368 des 195 624** premières clôtures (15,01 %) sont certifiées. Par exemple, `[2,−1,−2,−3]` clôt avec un ex æquo entre +2 et −2 : selon leur ordre, le bilan vaut −1 ou +1. Aucun des 250 824 zéros à parité impaire ne subsiste sans ex æquo.

Cela fournit un contrôle structurel pour tester une autre résolution ou une autre place : distinguer frontière vraiment robuste et égalité induite par arrondi. Le taux de 15 % décrit seulement cet alphabet très petit, pas les marchés. Deux exécutions identiques ; `node research/trame_parallel/gram_dominance_midrank.js`.
