# GRAM · Le ratio des prix se retourne, le leader normalisé ne change pas

Sur des rendements logarithmiques synchrones de deux actifs, le signe du rendement de leur ratio est celui de (r_A-r_B). Il n'est pas une troisième information indépendante quand on connaît déjà les deux rendements numériques. En revanche, la comparaison (r_A/s_A-r_B/s_B) répond à une autre question quand les deux échelles de dispersion (s_A,s_B) diffèrent. Fixer pour le test marché les échelles par médiane de rendements absolus sur les 24 observations **antérieures**, jamais par le rendement courant ou la donnée suivante.

Fermer à la première inversion stricte du rendement du ratio tandis que les deux actifs restent du même signe et que leur leader normalisé ne change pas. Fixture à échelles 1:2 : (2,3) puis (2,1) inverse le ratio de − à + mais conserve un avantage normalisé de A ; même échelle 1:1, cette fermeture est impossible. L'égalité d'un signe ne compte pas comme un retournement.

Sur 46 656 mots de trois paires, 840 fermetures (1,80 %), 432 à 2 puis 408 à 3. Le retournement brut sans garde ferme 25 650 fois ; sous régime de même signe 2 484 ; le leader normalisé en inversion simple 1 904. Réflexion des deux rendements : dates identiques, polarités opposées. Deux sorties identiques.

Rejeu prévu sur deux actifs spot et synchrones, avec contrôles ratio seul, normalisation seule, âge/masque, même état sans fermeture et quotients réellement accessibles. Si ancrage or, ne pas fabriquer de PAXG avant cotation et conserver la comparaison USD. Fenêtres communes, aucun fit à échelle manquante ou nulle et aucun score BTC à ce stade.

[Code](../../../research/trame_parallel/gram_relative_quote_stable_normalized_leader.py) · [Métriques](metrics.json).
