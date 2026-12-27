# Partage latent préquentiel des 21 experts H+1

[Protocole](PROTOCOL.md) gelé au commit 59e002f84a0f43504f3af1c0c6c87b2c37b8c290. 42/42 BA des experts reproduites, 16 rejeux de routeurs (21 fits de base déjà comptabilisés), fixtures PASS, 16 SHA, reset à chaque fenêtre sans octobre. BA en %.

| Fenêtre | LAST | UNIFORM | SHARE0 | SHARE720 | SHARE168 | SHARE24 | HARD168 | LAG168 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54.903 | 54.357 | 54.765 | 54.299 | 54.037 | 54.405 | 52.838 | 54.268 |
| 2019NovDec | 57.119 | 54.708 | 56.844 | 56.844 | 56.156 | 55.198 | 54.009 | 55.744 |

Aucun routeur ne dépasse LAST, ni direction ni NLL équilibrée. SHARE0 54,765/56,844 % contre LAST54,903/57,119, seulement 4/6 décisions modifiées. SHARE168 54,037/56,156, HARD168 52,838/54,009. SHARE24 change l'argmax 390/449 fois mais seulement 151/122 décisions vs LAST. Le partage uniforme du prior peut attribuer davantage de masse aux variantes LAST redondantes ; on n'a pas dédupliqué selon TEST et les résultats ne démontrent pas qu'un autre prior résoudrait ce problème. L'oracle de ce menu atteint près de99 % avec connaissance de l'avenir mais l'apprentissage après vraie clôture ne suffit pas. Pas de choix après résultat. [Agrégats](metrics.json), [code](run.py), pas CUT apparié, réserve fermée, aucune promotion.
