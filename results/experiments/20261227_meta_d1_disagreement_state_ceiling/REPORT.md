# Le plafond d'un routeur à états de désaccord

Protocole préalable [b988dfe](https://github.com/goldaj/trame-chartist-research/commit/b988dfe0479d8e64fd9dd369e1d55f8e46b588dc). 3 experts réajustés avant 6 fenêtres (18 rejeux), 1826 OOF/731 TEST. Parité couverture libre et vote avec lot bibliothèque sélectionnée, fixture oracle par cellule, deux calculs identiques : PASS. Six routeurs causaux et douze diagnostics oracle. Oracle min20 impose 20 cas dans l'état TEST lui-même ; ce critère reste non causal. Le témoin CONTROL est un pseudo-calendrier déterministe indépendant des prix, pas une permutation statistique de labels. 

| État | Cellules TEST | Médiane support | Origines sans 20 OOF | Causal % | Borne Δ LAST pp | Oracle libre par état % | Oracle min20 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| PATTERN | 8 | 103 | 0 | 50.850 | -10.023 | 57.432 | 57.432 |
| BAG | 16 | 34 | 0 | 50.899 | -10.308 | 58.149 | 57.947 |
| MAG | 24 | 32 | 0 | 51.684 | -9.596 | 59.145 | 58.367 |
| WEEK | 56 | 14 | 31 | 51.136 | -10.325 | 61.888 | 58.447 |
| BAGMAG | 47 | 11 | 57 | 51.515 | -9.687 | 60.824 | 58.379 |
| CONTROL | 56 | 12 | 22 | 49.956 | -11.319 | 61.094 | 58.113 |

LAST 57,362 %, vote 50,850 %, choix idéal libre chaque jour 92,900 % (non causal). Même en connaissant les réponses, une règle fixe qui ne lit que les trois votes ne peut atteindre plus de **57,432 %** ; inclure l'amplitude mène à59,145 %. Le calendrier WEEK permet un oracle par état 61,888 %, mais le pseudo-calendrier sans information de marché donne déjà61,094 % ; le support médian 14 et12 explique pourquoi la fragmentation peut artificiellement ouvrir cette marge. En exigeant 20 cas TEST, les plafonds deviennent 58,447 % (WEEK) et 58,113 % (CONTROL). BAGMAG oracle60,824 % tombe58,379 %. Aucun des six routeurs causaux n'approche LAST ; meilleur MAG51,684 %, borne−9,596 pp. La complémentarité existe mais n'est pas détectable par ces seules catégories stables. La borne bootstrap sur oracle optimisé est descriptive et n'est pas un test de généralisation.

Conclusion : ne pas se contenter d'augmenter le nombre d'états ou d'optimiser une règle de bascule sur ce moniteur. Besoin d'une information observée nouvelle avec couverture des erreurs et stabilité entre périodes. TWIN non apparié, réserve fermée, aucune promotion. Code et agrégats seulement, `node runner.js <CSV borné>`.
