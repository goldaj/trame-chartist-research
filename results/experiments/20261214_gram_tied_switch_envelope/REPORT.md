# GRAM — Une alternance certaine doit survivre à l’ordre inconnu

Dans un groupe au même timestamp, un ordre peut produire beaucoup de bascules de signe et un autre très peu. Pour chaque couple premier/dernier, le nombre de séries de signes doit pouvoir être alimenté par les comptes +/−. Propager les bornes par signe terminal préserve toutes les extrémités atteignables : le coût de liaison du groupe suivant dépend seulement de ce signe. Émettre au seuil de trois changements seulement si la borne basse atteint trois.

Sur **1 728** panneaux exhaustifs de trois groupes, **216** dépassent le seuil de manière certaine ; **1 134** ne le franchissent que pour certains ordres. Trier les + avant les − donne **810 déclenchements non justifiés** ; compresser au signe majoritaire manque **les 216** déclenchements certifiés. Deux groupes de tailles 3/3 et histogramme total 3+/3− peuvent donner intervalle **[1, 1]** si chacun est pur, ou **[2, 5]** s’ils ont des mélanges opposés.

Le certificat ne permet ni de retrouver l'ordre réel ni de dater une alternance à l'intérieur d'un même groupe. Pour tester sa valeur, séparer les cas où le seuil est franchi seulement après avoir admis un groupe mélangé de ceux où les groupes purs suffisent. Aucun score BTC. Gel `6cd6704110b5b45c76c2a3d79b1344b743d5202f`, rejeu `python run.py`.
