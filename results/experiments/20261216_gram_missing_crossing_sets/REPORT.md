# GRAM — Une barre manquante peut masquer un franchissement, sans en inventer

Sur **14 197 séquences incomplètes** de sept barres, décider « au moins trois passages autour d’un centre fixe » est **nécessaire sur 1 344**, **impossible sur 4 053**, et **indéterminé sur 8 800**. L’automate des signes et du compteur reproduit l’énumération des complétions, et se compose exactement sur **98 304 coupures** (séquences complètes incluses).

L’imputation « neutre » donne toujours le **minimum** de passages : supprimer un signe intermédiaire ne peut ajouter de changement entre ses voisins. Ainsi elle ne fabrique pas un faux passage, mais transformer son compte en réponse certaine masque les **8 800** cas indéterminés de la fixture. Pour une grammaire qui doit reconnaître les mouvements, mieux vaut un token « données insuffisantes », séparé du vrai « pas de passage ».

Les comptes possibles ne forment pas toujours un intervalle : **3 462** exemples incomplets ont un trou. Dans une suite de « − » avec un seul signe inconnu entre deux « − », le nombre peut être 0 ou 2, pas 1. Le résumé doit garder l’ensemble des états possibles si la question porte sur un nombre exact. Pour le seuil seul, saturer à trois préserve les trois décisions possibles. Données synthétiques uniquement, pas un taux observé sur BTC. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
