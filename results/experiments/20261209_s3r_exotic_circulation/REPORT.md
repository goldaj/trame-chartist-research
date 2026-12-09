# H1-869 · CIRCULATION

**Pas d’amélioration de la direction.** La troisième jambe complète un chemin orienté dans **3 367 h sur 7 952 (42,3 %)**. La différence avec CUT est **−0,113 point** sur ce même ensemble (IC 95 % par blocs mois [−0,279 ; +0,077]). À l’échelle de l’historique commun du projet : **55,694 % contre 55,714 %**, 59 décisions changées. Retarder une jambe d’une heure donne presque le même score.

| Coupe | Direction équilibrée, 7 952 H | Direction équilibrée, 43 800 H |
|---|---:|---:|
| Complétion du chemin | 53,608 % | 55,694 % |
| Première unanimité seule | 53,873 % | 55,742 % |
| Jambe ETH/BTC retardée | 53,608 % | 55,693 % |
| État final et moyennes | 53,684 % | 55,707 % |
| CUT sans ces volumes | 53,721 % | 55,714 % |

Le Brier de la coupe est 0,248206 sur support commun contre 0,248208 pour CUT. Le témoin sans chemin pose ses jetons plus souvent (6 038 h) : son petit écart brut ne prouve pas sa supériorité. Le cycle décrit le sens agrégé de trois marchés, pas une séquence de transactions attribuables à un acteur. Sept lignes de clôture invalide rejetées par marché ; juillet 2021 reste absent. Aucun téléchargement, ordre, prix brut ou prévision individuelle publié.

Préalable : [protocole](PROTOCOL.md), `25bf50db69746bb6134e0cf3c36490ae25c1532b`. TRAIN 2020 : 8 662 h communes, 3 645 clauses. MONITOR 2021 seul pour l’ajustement, CUT inchangé ailleurs. [Outil](../../../research/token_grammar/circulation_h1_869.py), [résultats et empreintes d’entrée](metrics.json). Deux répliques identiques (agrégats SHA-256 `eef42840ffc8a7d5e941aad3cced3563ab82fc8cbd37c27893b7539c3d682a63`, prédictions privées `2ade186dc711926e6c4a70de03b630310ee8529b7150aaf305a791d9dca41b34`). Depuis la racine du dépôt avec les caches TRIANGLEECHO : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.circulation_h1_869 SORTIE`. Réserve 2022–26 fermée.
