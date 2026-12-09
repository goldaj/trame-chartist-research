# D1-797 · FORBIDDENPHRASE

Le préfixe ferme quand le mot est nouveau pour le dictionnaire de l’heure précédente, alors que ses deux grands fragments y figurent déjà. Exemple : AB et BC sont connus, mais pas ABC. En M1, **1 790 jours sur 1 826 (98,0 %)** contiennent une telle coupe. La direction atteint **53,257 % contre 54,521 % pour TWIN** : −1,263 point (IC blocs mois [−2,081 ; −0,368], 78 décisions changées).

| Coupe | Émissions | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Mot nouveau, fragments connus M1 | 1 790 | 53,766 % | 53,257 % |
| Première absence sans fragments requis | 1 826 | 53,359 % | 53,808 % |
| Dictionnaire lu à l’envers | 1 772 | 53,181 % | 53,435 % |
| Mot nouveau, fragments connus M5 | 1 192 | 54,673 % | 53,622 % |
| TWIN | — | 54,521 % | 54,521 % |

Le point M5 de 54,673 % ne résiste pas au TRAIN plus long. En M1, ajouter 2013–14 fait passer les clauses de 635 à 1 245, mais ne montre pas de gain : −0,509 point (IC [−1,288 ; +0,359]). L’attestation des deux fragments montre que la grammaire repère une forme précise de nouveauté, pas qu’elle transporte un signal de direction. Brier 0,247826 contre 0,247736.

[Protocole](PROTOCOL.md) prépublié (`6b57579e7320199949dee2c1b40191c2037340cd`), [code et fixtures](../../../research/token_grammar/forbiddenphrase_d1_797.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`38679baa8754ecb30a8113d07a31fdf8eb7ab137a8998a35cab1af5b9f12f3e3`) et des sorties privées (`eb50f7c734a13f8664766a17113679bd3dab45e05becc95796f931f49abf1597`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.forbiddenphrase_d1_797 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
