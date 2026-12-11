# GRAM · Le mot change de quartile quand les extrémités sont fixées

À chaque préfixe de 5 à 8 lettres, calculer le rang lexicographique exact au sein des permutations **distinctes** du même histogramme. Comparer à son rang dans le sous-ensemble des mots dont les deux lettres de bord sont inchangées : cela revient à classer la partie intérieure. Utiliser les percentiles centrés (rang + 0,5) / taille et fermer à la première opposition stricte de quartiles extrêmes, avec au moins six permutations intérieures. Token : longueur, quantiles et taille intérieure. Ne pas redécouper lorsque la suite arrive.

Exemple 3·0·1·2·0 : rang 51/60 au sens zéro-indexé, intérieur 0/6. Le mot 3·2·1·0·0 a mêmes bornes et histogramme, mais rangs 59/60 et 5/6 ; il ne ferme pas. Une troisième lettre doit occuper une place différente, pas seulement apparaître. Contrôle futur : marge entre quantiles contre rang intérieur seul ; garde de médiane au lieu des quartiles ; durée, histogramme et bords seuls, inversion et permutation intérieure à environnement constant. Un rang simple à lire n’est pas une preuve de prévision.

Énumération indépendante JavaScript : **6 720 / 65 536** ferment (512, 1 856, 2 160, 2 192 de 5 à 8), contre **37 008** dans le témoin de médiane. [Fixture Python](../../../research/trame_parallel/gram_conditioned_permutation_rank.py). Aucun BTC ni fit ni compteur modifié.
