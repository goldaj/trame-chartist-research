# VALID — Apprendre uniquement sur les désaccords ne débloque pas J+1

Le routeur cherche directement à améliorer la précision directionnelle équilibrée : il n’apprend le choix qu’aux dates où TWIN et pression divergent, puis surpondère les vérités moins fréquentes. **42 changements en 2020, aucune correction nette ; aucun changement en 2021.**

| Bras | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Désaccords pondérés, avec état macro/crypto | 57,080 % | **55,698 %** |
| Même règle sans pondération | 58,113 % | 55,136 % |
| Même pondération sans état externe | 58,693 % | 55,417 % |
| Vérités retardées de sept jours | 57,488 % | **55,698 %** |
| Oracle rétrospectif, non déployable | 69,456 % | 59,214 % |

États à effectif suffisant : 48/25 origines, mais aucune des 25 ne passe le seuil en 2021. En 2020, 21 réparations pour 21 dégradations ; la différence de classes donne +0,428 point de score équilibré, intervalle apparié [−3,855 ; +4,211]. Sans état externe, l’effectif suffisant augmente (61/35), sans gain répété ; ni la pondération seule ni le délai de sept jours n’offrent une explication causale exploitable. L’oracle dispose de 45/13 corrections possibles, non captées en net par le routeur principal.

366/365 mêmes origines BTC, marqueur UTC passé et invariance des décisions sous changement des vérités futures vérifiée. Aucune réserve ni recherche de réglage. Rejouer avec les fichiers épinglés dans le [test des quatre filtres](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
