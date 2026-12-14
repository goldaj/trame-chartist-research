# GRAM — la dissymétrie des tables décalées est une aire avec un terme de bord

Une table binaire de m paires a pour déterminant m×n₁₁ − n₁·×n·₁. Appliquée aux deux sens de décalage, leur différence vaut exactement **m×aire discrète − différence du produit des marginales**. Cette différence est déterminée par les totaux de A et B et leurs premiers/derniers bits : enlever la première observation n'est pas enlever la dernière. Si les deux suites commencent et finissent au même niveau chacune, le terme est nul. Échanger les deux séries inverse strictement le signe.

Sur 65 536 mots synthétiques, la règle par déterminants ferme 31 592 fois contre 56 472 pour l'aire non corrigée, et 38 792 mots diffèrent en date, signe ou présence. Sur les **65 536 préfixes à bornes égales** (toutes longueurs testées), les conditions de coupure coïncident. Exemple : six paires 00, puis 01 et 10 ; l'aire brute ferme au dernier pas, le déterminant corrigé ne ferme pas. Une différence de frontière n'est donc pas à elle seule une source d'information indépendante. Le témoin à retenir est l'aire **plus les marginales et les bords** ; un comparatif sur l'aire seule risque d'attribuer au parseur un effet d'extrémité.

Reproduction : `python gram_lag_table_edge_correction.py`. Aucun essai prédictif ni accès à la réserve.
