# VALID · Écarter les bascules peu étayées ramène à TWIN, pas à l’oracle
Protocole préalable f3ffb52e03c27c25eac99ca00aa7725c63d7db8a. 209 experts natifs ; 1 030 désaccords sur 1 095 jours d'évaluation. Témoin **55,062 %**. Les quintiles 2017 sont discrets : la borne 1 crée une cellule vide puisqu'on ne traite pas les unanimismes. Le seuil d'équilibre du taux de réparation est la fréquence TRAIN de la classe opposée au sens TWIN (54,384 % lorsque TWIN prédit baisse et 45,616 % lorsqu’il prédit hausse), car la BA pondère de façon inverse fréquence les deux classes. Pas de cadence de bascule imposée.

| Décision à partir du TRAIN | Substitutions | Réparations / dégradations | BA |
|---|---:|---:|---:|
| Fréquence du groupe au-dessus du seuil | 365 | 178 / 187 | 52,668 % |
| Borne Wilson sur TRAIN entier | 0 | 0 / 0 | 55,062 % |
| Borne séparée dans chaque année TRAIN | 0 | 0 / 0 | 55,062 % |

La règle empirique fait mieux que la médiane des mêmes budgets stratifiés (50,832 %), mais reste nettement sous TWIN. Les règles plus prudentes **ne valident aucun groupe**, sans qu'on leur ait imposé une fréquence de changement. Les comptes Wilson sont utilisés comme filtre prudent, pas comme garantie d'indépendance entre années, de couverture sous dépendance ou de correction de multiplicité. Aucun seuil choisi sur MONITOR ni résultat unitaire ni réserve.
