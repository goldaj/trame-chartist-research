# VALID — Le troisième retard explique-t-il la scission XOR ?

Deux relectures identiques. La grammaire à trois retards ferme **93 756** doubles mots ; celle à deux retards, sur les mêmes lignes, en ferme **73 224**. Parmi les clôtures d’origine, 35 030 surviennent au même instant sans le troisième retard, 6 282 plus tôt, 7 084 plus tard, et **45 360 disparaissent**. Dans 44 752 clôtures, une seule voie exige le troisième retard dans tous ses minimiseurs ; dans 8 176, les deux l’exigent. Le test court n’est donc pas une simple copie de la frontière, mais reste un témoin obligatoire.

Au pas de scission, une ancienne loi commune peut commettre au plus deux erreurs supplémentaires (une par voie). D’où la borne exacte vérifiée sur tout le lot : **hausse du coût individuel total + surcoût d’une loi commune ≤2**. Le surcoût de deux (7 140 cas) n’arrive que si les deux coûts individuels restent fixes. Ces résultats portent sur la représentativité de la frontière, pas sur la direction du BTC.

Reproduction : `node research/trame_parallel/valid_binary_feedback_ablation.js`. Aucun ajustement, pas de nouveau décompte.
