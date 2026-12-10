# VALID · Placebo sur quatre têtes horaires
Les quatre têtes font au mieux +0,007 point face à CUT. En décalant ensemble leurs décisions au sein des mêmes mois, plages horaires et sens de référence, **36 placebos sur 199** font au moins aussi bien. Le 95e centile du meilleur gain placebo est +0,016 point. Le décalage conserve le nombre de modifications de chaque tête et leur recouvrement, mais casse leur lien avec le cas particulier.

Cela ne prouve pas une absence universelle de signal. Ce contrôle descriptif indique qu'il serait peu justifié de raffiner les poids des quatre têtes sur ces dates. Il ne corrige ni la sélection menée sur l'ensemble du dépôt, ni toute dépendance de marché : pas de valeur p confirmatoire.

Deux rejouages identiques, avant 2022 seulement. Pour reproduire : `PYTHONPATH=. python research/trame_parallel/valid_panel_placebo.py RANKVETO_NPZ BRAIDOPEN_NPZ SIMPSON_NPZ HALLOPEN_NPZ`. Aucune prévision individuelle publiée.
