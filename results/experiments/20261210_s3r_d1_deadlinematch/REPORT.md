# D1-897 · APPARIEMENT-ÉCHÉANCE

Le solveur exact ferme 909 fenêtres sur 1 826 et obtient **53,317 %**, contre **54,521 % TWIN**. Écart −1,204 point, IC mensuel apparié [−2,263 ; −0,176] points. La règle au plus proche ferme 747 fenêtres et donne 53,605 %, l’appariement sans contrainte de classe ferme 1 106 fenêtres et donne 52,690 %. Aucune variante ne bat TWIN. La version entraînée plus récemment atteint 52,002 % pour le solveur exact. Résultat exploratoire, réserve fermée.

[Préenregistrement avant ajustement](https://github.com/goldaj/trame-chartist-research/commit/d3ac4d0f4409d5ced6ae12566382b3fc9108c981), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/deadlinematch_d1_897.py /tmp/trame-d897`. Aucun prix ou cas publié. Même grammaire qu’à H+1.
