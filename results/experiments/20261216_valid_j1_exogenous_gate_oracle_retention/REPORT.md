# VALID — Le filtre externe élimine des corrections avant même le choix final

| Plafond en choisissant avec les réponses | 2020 | 2021 |
|---|---:|---:|
| Pression contre TWIN, toutes les origines | 71,069 % | 60,297 % |
| Origines avec quatre sources admissibles | 69,456 % | 59,214 % |
| Origines où au moins deux signaux sont présents | **59,213 %** | **56,767 %** |
| Même règle sur signaux retardés | 60,654 % | 56,232 % |
| **Performance causale du filtre**, sans réponses | **57,791 %** | **55,109 %** |

En 2020, le support commun garde 45/50 corrections accessibles, mais le filtre les réduit à 9/50. Même si ses 6 dégâts pouvaient être évités en connaissant les réponses, le plafond est sous 60 %. En 2021, le menu ne comporte que 17 corrections possibles, 13 avec quatre sources disponibles, puis seulement 4 dans le filtre et 6 dégâts. Même à choix parfait sans les contraintes de support, le budget réel de 10 décisions plafonne à 58,425 % en 2021 ; en 2020, ses 15 décisions pourraient atteindre 61,491 % si on les déplaçait avec la réponse. Les plafonds ne désignent pas quels jours choisir en temps réel.

Conséquence : ne pas confondre améliorer le choix dans la zone admise avec réintroduire des corrections éliminées en amont. Laisser davantage de jours ou moins de sources disponibles entrer dans le menu n’est pas à lui seul un gain causal. Origines, sources et parents identiques à [l’essai de fusion](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md), précontrôle UTC réussi. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`. Aucune réserve.
