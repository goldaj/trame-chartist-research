# Relais des queues à médianes identiques : distinct, mais aucun exemple dans le pilote

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. Deux suites de deux éditions ont les mêmes médianes, le même écart terminal de 30 points de base chaque jour, et un A/une B chacune. Le bord intermédiaire à 425 p.b. puis 405 p.b. produit AB ; dans l'ordre inverse, BA. Un témoin fondé sur les extrémités, la longueur ou le sac A/B ne distingue pas ces deux cas. X inclut une journée hors condition (médianes distinctes, baisse de queue adjacente ou aucune dispersion entre les trois).

**15 625 suites** énumérées, **93 750 contrôles de préfixe** sans réécriture, **5 810 relais** avec ordre et fenêtre respectés. La fixture apprend que le mécanisme encode de l'ordre que les marges effacent, pas que cet ordre prédit BTC.

Sur les cinq séances de [l'audit WORLD](../20261212_world_repo_nested_benchmark_probe/REPORT.md), la suite est **X, X, A, X, X** : seule l'édition portant le 17 septembre 2019 ouvre le fragment ; l'édition suivante le rompt. Aucun AB/BA sur cet extrait. Auditer d'abord la fréquence sur une archive élargie ; éviter un fit combinatoire avec trop peu de fragments. Un vrai test comparera aussi un modèle à états fixes recevant la même information. Aucun score, aucune réserve.
