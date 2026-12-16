# Le supplément d'oracle PAXG ne résiste pas aux témoins appariés

Le candidat récent change 94 décisions sur 365 origines BTC J+1 en 2021. On a conservé exactement le même nombre de changements par mois, par sens de TWIN et par disponibilité, puis déplacé leurs positions au sein de chaque groupe : 2 048 calendriers de comparaison, sans utiliser les réponses pour les construire.

- **Corrections exclusives : 31**, contre **39** à la médiane des calendriers appariés (quantiles 5e–95e : 32–45). 2 007/2 048 témoins font au moins aussi bien.
- **Oracle : 66,609 %** sur ces 365 jours, contre **68,748 %** médian. 2 000 environ font aussi bien (1 997/2 048). Le chiffre 62,488 % précédemment publié se rapportait à 731 origines, dont 2020 sans PAXG actif.
- **Prévision réelle : 50,174 %**, contre **52,367 %** à la médiane des témoins autant exposés, et **55,698 %** pour TWIN. Aucun signal retenu. Les deux autres variantes donnent le même diagnostic qualitatif.

Le nombre de corrections qu'un expert apporte à un oracle peut augmenter simplement parce qu'il contredit plus souvent le repère. Pour qualifier un futur expert, comparer d'abord au volume de bascules équivalent et vérifier ensuite un gain directionnel sans les réponses. Les quantiles de cette permutation restent descriptifs, pas une preuve d'absence universelle de signal. Réserve 2022–26 fermée.

[Protocole avant calcul](PROTOCOL.md), [code](run.py), [métriques](metrics.json), deux sorties identiques (SHA-256 f3d9c0559053406cde689f73886d075db94b5bd5846e222fe83c15d14a91ef75). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <PAXG-NOVEL-J1/run.py> <archives-PAXG-avec-checksums> <panel-J1-prive>`.
