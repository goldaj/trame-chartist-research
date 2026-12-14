# USDC/USDT au sein d’une signature de désaccord : pas d’amélioration exploitable

Support apparié 2021 : **8 569 heures / 352 jours** (table signale 9 signatures retenues et 5 538 h ; 2 signatures et 67 j). T4 2020 seul pour tous les apprentissages et seuils préspécifiés. CUT/TWIN **53,807 / 56,583 %** sur ce lot. Table de signature avec repli **53,914 / 57,494 %** ; les intervalles contre repère comprennent zéro.

- **H+1 :** les trois variables sont rejetées par TRAIN (coefficient zéro), y compris le témoin retardé. Aucun changement de décision face à la table.
- **J+1 :** amplitude USDC/USDT contemporaine **57,506 %**, à peine +0,013 point par rapport à la table. 38 décisions distinctes, 19 réparations et 19 dégâts contre la table, IC95 % apparié [−3,194 ; +3,135] points. La perte logarithmique au sein des cellules se **dégrade** de 0,1350 par rapport au prior. La rotation intra-cellule typique dégrade davantage (médiane +0,1949, 2/64 aussi bonnes ou meilleures que l'observation) ; ce n'est pas une p-value et ne rend pas le signal utile. Largeur retardée 56,079 %, écart de niveau ignoré.

Le cours spot direct USDC/USDT ne permet pas de désigner quel stablecoin s'écarte du dollar. Emission possible à chaque origine, pas de cadence minimale. SHA d'archives, limites OHLC/temps, fixture de clôture et garde de labels passés. Aucun accès réserve et aucun résultat unitaire. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_stablecoin_within_vote_signature.py RACINE MANIFESTE SEUILS_NATIFS` ; ne pas optimiser le lissage sur ce MONITOR.
