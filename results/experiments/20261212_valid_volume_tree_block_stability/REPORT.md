# H+1 : l’interaction volume × arbre résiste aux blocs plus longs, mais pas le gain contre CUT

Rejeu exact des 43 800 origines, paramètres, seuil et matrices du test initial. Sur les 61 mois UTC (dont un mois de bord avec une seule origine), bootstrap mensuel apparié : contraste **+0,149 pt [ +0,038 ; +0,255 ]**, contre **[ +0,031 ; +0,267 ]** en blocs hebdomadaires. Arbre résidu vs CUT : **−0,229 pt [ −0,411 ; −0,047 ]** en blocs mensuels.

| Année UTC de l’origine | Origines | Interaction (pt) | Arbre résidu − CUT (pt) | Interaction sans l’année (pt) |
|---|---:|---:|---:|---:|
| 2016 | 1 | non défini | non défini | +0.149 |
| 2017 | 8760 | +0.297 | -0.150 | +0.112 |
| 2018 | 8760 | +0.216 | -0.134 | +0.132 |
| 2019 | 8760 | -0.088 | -0.294 | +0.208 |
| 2020 | 8760 | +0.343 | -0.334 | +0.100 |
| 2021 | 8759 | -0.021 | -0.209 | +0.191 |

**Conclusion.** Retirer n’importe quelle année laisse le contraste agrégé positif, mais son signe s’inverse en 2019 et 2021 pris séparément. Et l’arbre résidu est sous CUT chacune des cinq années exploitables. Le séparer du résultat sur la représentation : l’interaction n’est pas une preuve d’amélioration de la direction. Même MONITOR ; aucune validation indépendante ni promotion de modèle, réserve fermée.

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Pour rejouer, copier le `check.py` de la version initiale `42ee804` en `base.py` à côté du présent programme, tel qu’extrait du connecteur sans saut de ligne final (SHA vérifiée). Exécuter depuis la racine des données qualifiées et sur un seul fil CPU. Année 2016, une seule origine : pas de précision équilibrée annuelle. Laisser cette origine dans le bloc de bord conserve la cohorte gelée.
