# VALID : le signe du volume ne suffit pas à choisir entre deux experts

Diagnostic BTC J+1 après le résultat 2020 de nine_vol. Les empreintes des trois entraînements et scores reproduisent le [test d’origine](../20261215_d1_signed_rank_price_volume_ablation/REPORT.md). Deux portes sans entraînement supplémentaire, décidées avant calcul ; les années sont déjà connues, ceci n’est pas une confirmation.

| Année | Jours | Désaccords | TWIN | nine_vol seul | Retenir si volume ≥ veille | Retenir si volume < veille | Oracle à deux |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019 | 365 | 56 | 52,50 % | 51,70 % | 51,75 % | 52,45 % | 59,76 % |
| 2020 | 366 | 34 | 56,65 % | 60,06 % | 58,35 % | 58,36 % | 63,02 % |
| 2021 | 365 | 42 | 55,70 % | 55,68 % | 54,96 % | 56,42 % | 61,43 % |

Chaque porte produit environ la moitié du gain de 2020, sans surpasser son propre témoin à budget égal : 343/512 et 382/512 font au moins aussi bien. Le seul gain 2021 est la porte négative (+0,72 point, 13 corrections contre 10 dégradations) ; 166/512 témoins l’égalent ou la dépassent. Elle est légèrement sous TWIN en 2019 malgré une réparation brute de plus, car les classes n’ont pas le même poids. Pour le protocole « oracle d’abord », plus important : le menu TWIN + nine_vol ne permet même pas 60 % en 2019 avec les réponses. **Ne pas promouvoir, ne pas ajuster davantage sur le signe seul.**

Jour origine à minuit UTC, deux journées entièrement closes, repli TWIN lorsque les observations manquent, seuil natif inchangé. Les tirages conditionnent uniquement le trimestre et la classe prédite par TWIN, pas la réponse. Bornes unilatérales 95 % par bootstrap de mois, estimation exploratoire. La règle utilise aussi la probabilité de nine_vol lorsqu’il ne change pas la décision et que le signe remplit sa condition ; Brier mesure ces écarts, pas uniquement les bascules. Exécution du [code](check.py) en un fil, avec les mêmes entrées et dépendances que le replay D1 ; empreintes des recettes dans [metrics.json](metrics.json), sans prix ni prédiction individuelle. Réserve 2022–26 fermée.
