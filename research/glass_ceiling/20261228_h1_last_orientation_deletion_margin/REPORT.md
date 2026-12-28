# Marge exacte de suppression de l'orientation LAST H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/866d08e088ee140bb0d85750504765c27aaafb9b/research/glass_ceiling/20261228_h1_last_orientation_deletion_margin/PROTOCOL.md). 10 diagnostics TRAIN uniquement, 1 044 tables synthétiques vérifient exactement l'algorithme des deux cellules contre toutes les suppressions. 12 archives natives Bitstamp 2018, SHA256 contrôlés, grille horaire complète. Pas de lecture 2019 ni de réserve.

| Menu | N | lissage s | signe initial | suppression arbitraire (≤0 / <0) | bloc contigu (≤0 / <0) | préfixe (≤0 / <0) |
|---|---:|---:|---:|---|---|---|
| 2018 | 8749 | 0 | -1 | 966 (11,04 %) / 966 (11,04 %) | 8467 (96,78 %) / 8474 (96,86 %) | 8745 (99,95 %) / — |
| 2018 | 8749 | 2 | -1 | 966 (11,04 %) / 966 (11,04 %) | 8467 (96,78 %) / 8474 (96,86 %) | 8741 (99,91 %) / 8741 (99,91 %) |
| T1 | 2149 | 0 | -1 | 199 (9,26 %) / 199 (9,26 %) | 1879 (87,44 %) / 1882 (87,58 %) | 2108 (98,09 %) / 2108 (98,09 %) |
| T1 | 2149 | 2 | -1 | 199 (9,26 %) / 199 (9,26 %) | 1879 (87,44 %) / 1882 (87,58 %) | 2108 (98,09 %) / 2108 (98,09 %) |
| T2 | 2173 | 0 | -1 | 274 (12,61 %) / 274 (12,61 %) | 2161 (99,45 %) / 2161 (99,45 %) | — / — |
| T2 | 2173 | 2 | -1 | 275 (12,66 %) / 275 (12,66 %) | 2161 (99,45 %) / 2161 (99,45 %) | — / — |
| T3 | 2197 | 0 | -1 | 228 (10,38 %) / 228 (10,38 %) | 2191 (99,73 %) / 2192 (99,77 %) | 2193 (99,82 %) / — |
| T3 | 2197 | 2 | -1 | 228 (10,38 %) / 228 (10,38 %) | 2191 (99,73 %) / 2192 (99,77 %) | 2193 (99,82 %) / — |
| T4 | 2197 | 0 | -1 | 263 (11,97 %) / 263 (11,97 %) | 2173 (98,91 %) / 2176 (99,04 %) | 2193 (99,82 %) / — |
| T4 | 2197 | 2 | -1 | 263 (11,97 %) / 263 (11,97 %) | 2173 (98,91 %) / 2176 (99,04 %) | 2189 (99,64 %) / 2189 (99,64 %) |

Le signe de l'association au départ est négatif dans les dix cas. Pour le LAST lissé s=2, l'année entière exige au minimum **966/8 749 suppressions arbitraires (11,04 %)** pour inverser strictement le signe, ou **8 474/8 749 (96,86 %) consécutives**. Sur les trimestres séparés, même avec des tailles proches du TRAIN J+1 fin2017 (2 181), il faut au moins 199 à 275 suppressions arbitraires. Le cas quotidien exigeait seulement 2/2 181 (0,092 %) (voir [diagnostic J+1](../20261228_d1_last_orientation_deletion_margin/REPORT.md)). L'ordre de grandeur diffère donc, même à taille comparable. Pas de comparaison appariée de périodes ni de probabilité de basculement. Une association moyenne plus forte peut être stable sous suppression dans cette collection sans transport futur.

## Exactitude de la recherche

Avec D>0 on retire dans 00 et 11 ; avec D<0 dans 01 et 10 : retirer d'une autre cellule ne peut aider à traverser zéro, et remettre un élément supprimé hors de ces cellules conserve la présence des classes. Les deux cellules admissibles appartiennent à deux classes de cible distinctes. À k suppressions, q est borné par les capacités c et e : max(0,k−e)≤q≤min(k,c). Le produit des deux cellules restantes lissées est concave en q ; le minimum est donc à une extrémité. Parcours des budgets croissants, différence entre atteindre zéro et dépasser strictement zéro. Pour les blocs on balaie toutes les longueurs admissibles et tous les débuts, sans supposer de monotonie entre longueurs ; comparaisons par sommes cumulées (et préfixe explicite). — : aucune suppression valide dans cette famille ne donne le résultat. Les unités supprimées sont des observations de transitions TRAIN (pas une reconstruction de bougies après interruption du marché).

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4>`. Code, paramètres, hashes et agrégats seulement. Les archives Bitstamp déjà qualifiées pour étude non commerciale ne sont pas redistribuées. Diagnostic adversarial, pas nouvelle prédiction ni validation de performance ; même score de référence gelé CUT non apparié, aucun 60 % confirmé.
