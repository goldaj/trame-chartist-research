# D1 — Un passé plus long améliore un lot, pas le suivant

| Amplitude marginale : moyenne des quatre Brier | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence simple | 0,19675 | **0,18983** |
| Contexte majoritaire, prior général | 0,19506 | 0,19018 |
| Prior moitié contextuel, dernière année | 0,19326 | 0,18985 |
| Prior moitié contextuel, tout l’historique admissible | **0,19277** | 0,18989 |

Même poids total. Le prior court utilise 345 clôtures, le long 2 166 puis 2 896. Face à la fréquence simple, le prior long donne un gain de 0,00398 sur 2018–19 (IC [+0,00050 ; +0,00830]) mais le développement n'apporte rien de répliqué en 2020–21. Sa différence face au prior court reste incertaine dans les deux lots. La version large ne mérite donc pas d'être sélectionnée simplement parce qu’elle donne le meilleur premier score. Cohortes et TWIN identiques, garde des entrées et purge conservées. Pas de score directionnel nouveau, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
