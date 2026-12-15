# H1 · Le transport M1 bien aligné bat le déphasage une année, pas CUT

Comparer les distributions de log-rendements minute des deux heures précédentes par quarts d’heure. Le test synthétique distingue deux heures de même distribution globale dont les deux moitiés sont inversées. Les distances ordonnées changent face à la version déphasée sur **8 758/8 759** heures 2020 et **8 759/8 759** en 2021.

|  | 2020 | 2021 |
| --- | ---: | ---: |
| CUT | 56,825 % | 53,813 % |
| Résumé et transport global | 56,759 % | 53,809 % |
| Quarts d’heure alignés | 56,819 % | 53,799 % |
| Quarts déphasés de 30 minutes | 56,538 % | 53,707 % |

L’alignement améliore le témoin déphasé de **+0,281 point** en 2020 (IC95 [0,033 ; +0,515]), mais l'effet ne se reproduit pas en 2021 (+0,091 point, IC95 [−0,137 ; +0,328]). **CUT est déjà au-dessus de l'alignement dans les deux lots**. Face à CUT : 51 réparations/52 dégradations puis 49/50, IC95 [−0,199 ; +0,182] puis [−0,276 ; +0,233]. La structure temporelle a un effet, mais ici le déphasage dégrade davantage qu’un meilleur alignement n’aide à prédire.

Toutes les minutes de chaque fenêtre sont clôturées, restauration CUT en cas de fenêtre manquante. Rejouer au checkout TRAME avec `PYTHONPATH=. python check.py <pilote M1 épinglé>` sur un fil CPU. Pas de réserve ni données individuelles.