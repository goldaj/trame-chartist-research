# VALID — ajouter la marge ne suffit pas pour choisir le bon vote

Même menu de deux experts et même MONITOR 2019–2021 que [le premier routeur](../20261214_valid_per_origin_disagreement_router/REPORT.md). Les marges sont les distances absolues entre probabilité du repère et son seuil, en quartiles fixés en 2017–18 séparément pour hausse et non-hausse. La décision garde sa liberté de changer à chaque origine.

| Précision équilibrée | H+1 (26 279 h) | J+1 (1 095 j) |
|---|---:|---:|
| CUT / TWIN | 55,964 % | 55,062 % |
| Meilleure table après coup : motif seul | 55,964 % | 55,062 % |
| Meilleure table : motif + signe du repère | 55,979 % | 55,062 % |
| **Meilleure table : motif + signe + marge** | **56,134 %** | **56,233 %** |
| Table signe + marge **apprise avant** MONITOR | 56,048 % | 53,784 % |
| Arbitre idéal qui connaît la réponse de chaque origine | 87,197 % | 84,509 % |

H+1 : la table figée avant le test change 295 votes, avec 158 réparations et 137 dégâts. Gain de **+0,083 point**, IC95 % par mois **[−0,022 ; +0,190]** : non confirmé. J+1 : 198 changements, 99 réparations et 99 dégâts, delta équilibré **−1,278 point**, IC95 % **[−3,297 ; +0,732]**. La meilleure table rétrospective laisserait encore plus de 3,7 points à gagner aux deux horizons ; ces trois descripteurs du menu ne suffisent pas à atteindre 60 % dans ce test. Ne pas traiter la petite hausse H+1 comme une amélioration validée. La limite ne s'applique pas à un autre menu, une information de marché indépendante ou un autre type de routeur.

Les décisions de transfert sont issues de 17 520 heures et 730 jours d’amorçage, avec réponses strictement clôturées avant le premier instant MONITOR. Code de cellule : motif 1 = second expert seul, 2 = premier seul, 3 = les deux ; sous-codes du signe puis du quartile comme dans [le code](router_margin_cell_capacity.py). Les deux sorties de marché sont archivées ; leur disponibilité réelle n’est pas reproduite ici. Aucun usage de la réserve, aucune action de trading.

`python router_margin_cell_capacity.py RACINE REGISTRE.json` reproduit le calcul. Baseline, preuves de hachage et tous les comptages par cellule sont disponibles, sans lignes de marché individuelles.
