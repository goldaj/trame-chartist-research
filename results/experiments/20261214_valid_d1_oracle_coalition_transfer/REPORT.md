# VALID · Trois experts concentrent 91,6 % des réparations accessibles à J+1

[Protocole gelé](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur 176 jours au S1 2021, l’oracle choisit un sous-ensemble en connaissant l’issue de chaque jour et en conservant TWIN si personne ne corrige son erreur. Les identités sont gelées, puis mesurées **avec un oracle** sur 178 jours au S2. La sélection des identités transfère ; pas le choix du bon expert au jour le jour.

| Taille | Plafond S1 | Même menu S2 | Meilleur menu en connaissant S2 | Médiane des menus S2 |
|---:|---:|---:|---:|---:|
| 1 | 80,114 % | 77,654 % | 77,654 % | 66,563 % |
| 2 | 91,477 % | 87,121 % | 87,121 % | 77,420 % |
| 3 | 97,727 % | 92,202 % | 92,202 % | 83,898 % |
| 4 | 98,295 % | 94,451 % | 94,451 % | 87,626 % |
| 5 | 98,864 % | 94,995 % | 94,995 % | 91,620 % |
| 6 | 99,432 % | 94,995 % | 95,538 % | 93,327 % |
| 7 | 99,432 % | 94,995 % | 95,538 % | 94,995 % |
| 8 | 99,432 % | 95,538 % | 95,538 % | 95,538 % |

Le trio WORLD / position / dislocation couvre 91,616 % de la masse équilibrée réparable du menu complet au S2. Avec BIT long on arrive à 97,269 %. Les huit réunis peuvent corriger 75 puis 71 erreurs ; l’exclusivité passe de FIFO au S1 à ADS au S2 parmi ces deux experts. **Sans réponses, le vote fixe à huit fait 55,081 % au S2 contre 55,738 % TWIN**, et 56,250 % contre 56,818 % au S1. Les menus chevauchent les mêmes jours ; la médiane des combinaisons n’est pas un test de significativité, et le témoin joint antérieur reproduit un plafond élevé. Un trio plus petit facilite le prochain test de routage ; ce n’est ni une précision prédictive à 92 % ni une validation des 60 %.

Rejouer avec un seul fil CPU : appeler `python check.py` en utilisant les arguments de [l’audit du routeur crédible](../20261214_valid_d1_causal_expert_credible_gate/REPORT.md), d’abord le script épinglé à l’entrée, dont l’empreinte est dans le code. Entraînements sous-jacents et représentations inchangés. Aucun résultat unitaire publié et réserve 2022–26 fermée.