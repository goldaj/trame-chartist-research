# VALID · Les deux votes causaux au-dessus de 60 % en 2020 restent sous 57 % à la borne basse

| Règle J+1 | Score 2020 | Borne inférieure 95 % | Borne ajustée, cinq bras | Retraits d’un seul mois encore ≥60 % |
|---|---:|---:|---:|---:|
| Majorité systématique | 62,68 % | 58,45 % | 56,67 % | 12 / 12 |
| Mémoire globale, 4 désaccords | 60,42 % | **56,28 %** | 54,70 % | 7 / 12 |
| Mémoire globale, 12 désaccords | 61,13 % | **56,80 %** | 54,95 % | 11 / 12 |

Malgré 7 et 11 retraits d’un mois qui gardent un score ponctuel supérieur ou égal à 60 %, les deux mémoires corrigent sur **six mois seulement**. Ce contrôle n’enlève qu’un mois à la fois, alors que le bootstrap mesure la variabilité quand plusieurs blocs changent. Le minimum sans un mois pour la mémoire à 12 désaccords est **59,9898 %**, donc inférieur à 60 %, même s’il se lit 59,99 %. En 2021, les deux fenêtres retombent à 55,70 % : aucune bascule, borne à 52,32 %. La majorité non filtrée baisse à 52,07 %. Les autres fenêtres restent sous 60 % en 2020 et 2021.

Même historique exploratoire que [l'étude source](../20261216_valid_j1_majority_feedback/REPORT.md), aucune sélection ni fit nouveau. Le rééchantillonnage de douze mois donne une mesure descriptive, la correction conservatrice ne transforme pas le lot en validation indépendante. Réserve fermée ; [protocole](PROTOCOL.md) · [code](check.py) · [chiffres](results.json).
