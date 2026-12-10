# D1-915 · COURBURE-CORRIGÉE

Sur 1 826 jours, **53,851 %** contre **53,800 %** avec 10 pb : +0,051 point, 125 décisions changées au seuil officiel, IC mensuel apparié [−1,172 ; +1,258] point. TWIN reste à **54,521 %**. Le témoin sans suppression atteint 54,724 %, mais l’écart à TWIN (+0,204 point) a un IC [−1,029 ; +1,603] points et le score de Brier se dégrade. Aucune amélioration établie ; la résolution plus fine porte la couverture de 1 685 à 1 740 fenêtres sans démontrer un gain. Pas de nouvelle grammaire.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/fc9e84a2254c2bf5a370621d7df6252a4986d423), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/curvfine_d1_915.py /tmp/trame-d915`. Aucun prix ou cas publié, aucune réserve.

**Rectification du comptage :** 58 était le total au seuil fixe 0,5 ; la décision du protocole utilise le prior de chaque journée, ce qui donne 125. Les scores et intervalles n’ont pas changé. [Audit](../20261210_valid_curv_pair/REPORT.md).
