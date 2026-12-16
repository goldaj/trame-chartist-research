# H+1 — Apprendre des analogues récents améliore parfois les probabilités, pas la direction

Comparaison appariée sur 8 760 heures dans chaque lot. Six signes de dix minutes ; le voisinage trie les 720 heures passées admissibles par ressemblance, garde au plus 64 analogues du même côté CUT et corrige à partir de leurs erreurs. Le bras figé conserve sa bibliothèque, le témoin courant lit simplement les 64 plus récents du même côté.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | **53,807 %** |
| Analogues actualisés | **57,107 %** | 53,365 % |
| Récence seule | 56,497 % | 53,239 % |
| Analogues figés | 56,792 % | 53,767 % |

En 2020, la ressemblance fait mieux que la récence seule : +0,610 point [0,151 ; 1,068]. Mais ce contraste ne se répète pas en 2021. Comparé à la bibliothèque figée, le Brier baisse de 0,00143 en 2021 [0,00068 ; 0,00223], alors que la direction recule de 0,402 point ; l’intervalle directionnel inclut zéro. Face à CUT, aucune hausse répétée de direction ou de qualité probabiliste. La boucle « prédire, noter, apprendre » fonctionne, mais n’améliore pas tous les décodeurs ni toutes les métriques.

Mutation d’une réponse future testée, empreintes et clôtures du parent vérifiées. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
