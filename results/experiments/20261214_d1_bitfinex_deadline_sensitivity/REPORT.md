# Bitfinex J+1 : enlever cinq minutes ne change pas le premier passage utilisé

Mêmes 43 dates 2020–21, TWIN 55,95 %, quorum et seuil inchangés. La coupure plus prudente (−10 min au lieu de −5, soit 7 min par fenêtre au lieu de 12) réduit les votes quotidiens de premier passage **24 → 21**. Les trois perdus concordaient déjà avec TWIN : la décision finale reste identique 43/43, soit le même **62,77 %** local, mêmes 7 réparations et 4 dégradations. Ce ne sont pas 43 observations nouvelles.

Le solde terminal passe de 18 à 14 votes, avec 10 en commun. Six décisions changent (3 réparations et 3 dégradations par rapport à la première coupure) : 58,23 % → 58,12 %. Sur le masque commun, chaque propre bras donne les mêmes décisions aux deux échéances. Ce résultat porte sur la stabilité de fenêtre, non sur la preuve d’une marge de réception.

Le [pilote précédent](../20261214_d1_bitfinex_four_window_pilot/REPORT.md) reste à **54,67 %** au global avec repli ; son intervalle de gain local inclut zéro et le contraste premier passage/solde à même masque ne se départage pas. Ne pas convertir la stabilité sur les mêmes jours en réplication. Aucun seuil déplacé, réserve fermée.

Rejeu avec les dépendances décrites dans le pilote initial. [Protocole](PROTOCOL.md) · [Code](d1_bitfinex_deadline_sensitivity.py) · [Mesures](metrics.json).