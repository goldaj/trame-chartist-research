# H+1 · Réviser TWIN ne donne pas une meilleure direction horaire

**26 257** origines jointes sur **26 279** suivies en 2019–21. 423 des 1 096 éditions quotidiennes changent de sens, donc l’absence de gain ne vient pas d’un manque de variations. À chaque heure le modèle peut corriger CUT ; l’édition TWIN n’entre qu’une heure après minuit UTC.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,964 % | — |
| Âge | 55,930 % | 33 / 42 |
| Marge TWIN | 55,763 % | 827 / 879 |
| Ajout de la révision | 55,660 % | 748 / 829 |
| Révision à poids décroissant | 55,636 % | 760 / 847 |
| Placebo : révision de la veille | 55,789 % | 867 / 912 |

Borne inférieure unilatérale de l’écart révision vs CUT : **−0,588 point**. Quelques faibles différences de Brier n’améliorent pas les décisions. Aucune variante retenue. La différence d’éditions n’est pas une mise à jour de la même cible J+1 : elle compare deux prévisions successives visant des clôtures différentes. Rejouer `python run.py RACINE_ARTEFACTS` ; deux archives bornées épinglées et aucun accès à la réserve 2022–26.
