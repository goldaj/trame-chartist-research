# J+1 : l'ordre hebdomadaire résiste au témoin, pas à TWIN
Sur 1 826 mêmes jours pré-2022, la permutation causale personnalisée par origine garde exactement les deux sommes de paires, mais change les signes ordonnés sur 743 fenêtres (40,69 %).

| Représentation | BA | Corrections / dégradations vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Deux sommes (compression d'origine) | 52,869 % | 234/260 |
| Signe récent seul | 53,106 % | 301/321 |
| Quatre signes à leur place | 54,225 % | 275/277 |
| Quatre signes, swaps à l'intérieur des paires | 51,801 % | 305/350 |

L'ordre complet fait +2,424 points face au témoin permuté, IC apparié [ +0,658 ; +4,207 ] (200 réparations/157 dégradations face à lui). Mais il est **−0,296 point face à TWIN**, IC [−2,889 ; +2,037], et Brier brut 0,248280 contre 0,247736. C'est l'exemple d'une ablation informative qui ne donne pas un meilleur prédicteur : préserver l'ordre réduit le dommage ajouté par la représentation, pas les erreurs du repère de référence. Témoin unique et historique déjà utilisé : ne pas traiter cet IC comme une découverte confirmée. 25 mutations de cible et précontrôle UTC réalisés, aucune réserve ouverte.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes modules TWIN et métriques que [le pilote](../20261212_d1_weekly_chord/REPORT.md).
