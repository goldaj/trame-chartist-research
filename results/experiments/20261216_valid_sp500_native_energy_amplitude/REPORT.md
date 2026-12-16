# VALID — Sur le S&P 500 aussi, la concentration aide certaines périodes
Archives FRED du S&P 500, séances natives (pas le Bitcoin ni le jour civil). 1 259 séances avant 2022, TRAIN de 452 origines en 2017–18. Modèle en ligne utilisant seulement les réponses disponibles avec un délai d'une séance supplémentaire :

| Lot | Ratio seul : exact / Brier | + concentration : exact / Brier |
|---|---:|---:|
| 2019, 251 séances | 27,09 % / 0,202807 | 28,29 % / 0,203313 |
| 2020–21, 504 séances | 27,78 % / 0,203051 | **30,16 % / 0,193279** |

En 2020–21, le gain de Brier atteint **4,81 %** et le résultat exact progresse de **2,38 points** ; la version figée a aussi un Brier plus bas. En 2019, le nombre de tokens exacts progresse, mais le Brier se dégrade. Les deux dates d'apprentissage et lots restent distincts ; ce n'est pas une amélioration stable pour l'indice, ni une preuve de gain en direction. On ne peut pas attribuer l'écart de périodes à un régime précis avec ces deux lots seuls. Aucune valeur brute redistribuée ni réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Toutes les métriques](results.json).
