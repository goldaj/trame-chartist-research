# D1-1211 · Le pivot ordinal a assez de support, mais pas de gain

La règle du pivot commun passe le seuil minimal de support : **56 dates distinctes** en TRAIN. Sur les **1 826 jours**, **76 origines** ferment et le candidat atteint **52,784 %** contre **54,521 %** pour TWIN, delta **−1,737 point**, IC95 % mensuel **[−3,047 ; −0,517]**. Longueurs sans pivot **52,733 %**, durée seule **52,682 %**, fenêtre fixe **53,080 %**, histogramme **53,148 %**. Le modèle primaire change 185 décisions. Les 0,051 point par rapport aux mêmes longueurs ne suffisent pas à compenser le recul face au repère ou à l’histogramme.

La chaîne utilise des niveaux de clôture à six heures, ancrés à t−2d, non des prix bruts comme entrées du modèle. Fixture sépare un sommet commun d’une courbe sans montée admissible. Précontrôle UTC et deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_unique_ordinal_pivot_d1_1211.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).