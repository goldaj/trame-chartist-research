# VALID · Quartile global imposé par les bords

Sur [la grammaire de rang conditionnel](../20261211_gram_conditioned_permutation_rank/REPORT.md), deux extrêmes exacts suffisent à voir si le quartile global peut changer : intérieur trié croissant/décroissant, bords inchangés. Le rang lexicographique est monotone dans cet ensemble ; si le pire extrême reste dans le même quartile, aucun réordonnancement intérieur ne change cette partie du diagnostic. Le rang intérieur, lui, n’est pas constant.

Énumération indépendante JavaScript : **4 620 / 6 720 premières fermetures (68,75 %) ont leur quartile global déjà imposé** par les bords et les effectifs. Les 2 100 autres (31,25 %) ne l’ont pas. À 5 lettres 512/512 imposées ; aux longueurs 6–8, 1 216/1 856, 848/2 160, 2 044/2 192. La fixture initiale 3·0·1·2·0 est imposée (rangs globaux possibles entre 51 et 59 sur 60). Exemple non imposé : 2·0·2·1·1·0, global 71/90, bornes 66–89, intérieur 2/12.

Pour le pilote, distinguer la partie expliquée par l’alphabet et les bords d’une information d’ordre supplémentaire. Témoin simple : fermer à la même longueur, conserver histogramme et bords, masquer les rangs. Candidat secondaire : ablation stricte des quartiles imposés, seulement si ≥40 cas TRAIN. [Script Python](../../../research/trame_parallel/valid_conditioned_rank_forced_borders.py). Aucun BTC ni fit ni compteur modifié.
