# VALID — Un gain de probabilité peut venir des cas où la direction ne change jamais

Le mélange J+1 appris après chaque clôture a réduit l'erreur Brier en 2020, sans amélioration répliquée. **90,7 % du gain Brier 2020 vient des 232 jours couverts où TWIN et pression prévoyaient déjà la même direction.** Ces jours ne fournissent aucune possibilité de corriger un sens erroné avec ce menu. En 2021, l'erreur augmente au total : surtout sur les 264 jours d'accord, malgré un très petit gain Brier sur les 43 désaccords.

| Origines couvertes | 2020 | 2021 |
|---|---:|---:|
| Même direction | 232 | 264 |
| Direction différente | 77 | 43 |
| Réparations / dégradations du routeur causal | 33 / 28 | 1 / 1 |
| Réparations parfaites possibles, réponses connues | 45 | 13 |
| Précision directionnelle TWIN, sur tous les cas | 56,652 % | 55,698 % |
| Plafond du menu sur support, réponses connues | 69,456 % | 59,214 % |

L’« oracle » choisit après coup la probabilité dont l’erreur quadratique est la plus petite. À seuil directionnel commun, parmi deux probabilités, choisir la plus haute quand la vérité est haute, ou la plus basse quand elle est basse, minimise l’erreur et corrige toute direction corrigible. Vérifié sur 864 combinaisons synthétiques, puis ligne à ligne sur les mêmes experts gelés sans publier de cas individuels. Cela ne vaut pas pour des experts à seuils distincts. Ce plafond ne donne aucun signal déployable, et 2021 n’atteint pas 60 % même avec la réponse pour ce menu restreint.

Précontrôle UTC et test sous vérités futures inversées passés. Pas de nouveau fit ni réserve. Exécuter avec les mêmes trois fichiers épinglés et caches que le [test des quatre filtres](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats agrégés](results.json).
