# J+1 — le contraste orienté ne rattrape pas TWIN

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Fixture GRAM](../20261213_gram_dialect_interaction_identity/REPORT.md)

**299 jours TRAIN et 172 jours évalués où les deux clauses ferment**, repli TWIN ailleurs. Même état de veille pour tous. Après reconstruction de la branche choisie par M+I (moyenne + contraste orienté), les décisions reproduisent exactement le routeur dur.

| Lecture | Sur les mêmes 172 jours | Sur 1 826 jours |
|---|---:|---:|
| TWIN | 55,289 % | 54,521 % |
| Routage dur ou reconstruction M+I | 48,013 % | 53,826 % |
| Moyenne M | 46,970 % | 53,758 % |
| M + contraste non orienté en deux blocs | 45,455 % | 53,639 % |
| M + contraste orienté en deux blocs | 47,727 % | 53,817 % |

Les deux derniers modèles ont la même dimension. Conditionner le contraste au mode améliore le témoin non orienté sur ce lot, mais seulement **+0,059 point** sur la contrainte plus simple M en score complet, et reste **−0,704 point** derrière TWIN (12 réparations /25 dégradations). Ce petit lot n'établit aucune supériorité ; le nombre de paramètres est égal mais le changement de coordonnées et de variance ne garantit pas une pénalité fonctionnellement identique. Ne pas retuner sur ces dates. Garde UTC et répliques d'ajustement exactes, aucune réserve.