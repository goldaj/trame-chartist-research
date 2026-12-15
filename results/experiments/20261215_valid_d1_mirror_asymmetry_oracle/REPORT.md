# VALID · Les analogues élargissent l’oracle ; inverser les résidus ne les améliore pas

Sur les 1 826 jours J+1, comparer les deux bras qui utilisent **rigoureusement les mêmes voisins**, avec ou sans inversion de signe des résidus des voisins réfléchis. L’inversion change **322 décisions**, dont **155 réparations et 167 dégradations** par rapport au témoin à voisins identiques. En 2021 seulement, 42 réparations et 51 dégradations. L’hypothèse de symétrie n’aide donc pas le routeur réel testé.

Ajout au menu à six experts, avec les réponses connues : plafond initial **61,648 %** ; + voisins directs **67,234 %** (103 réparations nouvelles), + témoins à mêmes voisins sans inversion **66,030 %** (81), + miroir inversé **65,844 %** (78). Les trois ensembles donnent **70,929 %** après choix rétrospectif à chaque origine. Il s’agit d’un menu réduit et d’un oracle, non d’une performance en prévision. Il ne faut pas l’additionner aux plafonds des autres menus.

Les témoins de calendrier et de côté TWIN, à densité de désaccords et intersections identiques, égalent ou dépassent les apports respectifs **413/512, 489/512, 511/512**. Cela indique plus de choix, pas un placement efficace des décisions. Aucun réglage après observation ; prochaines pistes : signal d’erreur réellement différent, ou séparation causale des deux populations de trajectoires, sans interpréter la proximité géométrique seule comme fiabilité.

Rejouer au sein du corpus pré-2022 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/d1_mirror_analogue_residual/check.py chemin/d1_budget_diversity/check.py chemin/menu_familles/check.py chemin/d1_rearmed_return_counts/check.py chemin/d1_signed_run_normal_form/check.py chemin/d1_extrema_timestamps/check.py`. Aucune réserve ni cas individuel diffusé.
