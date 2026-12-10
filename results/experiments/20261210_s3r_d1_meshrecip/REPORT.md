# D1-894 · MESH-RECIPROCAL

La réciprocité monte à **54,318 %** sur 1 826 jours, contre **53,411 %** pour la répétition directe et **54,521 %** pour TWIN. L’écart paire à paire contre la grammaire directe (+0,907 point) n’est pas établi : IC mensuel à 95 % [−0,394 ; +2,144] points. La version entraînée plus récemment retombe à 52,020 % et la mèche retardée à 52,665 % (TRAIN long). Le Brier baisse de 0,247736 à 0,247369 face à TWIN, sans en battre la direction. La règle ferme 1 017 fenêtres, contre 996 pour la répétition. Aucun nouvel identifiant de grammaire : même règle qu’à H+1.

[Préenregistrement précédent l’ajustement](https://github.com/goldaj/trame-chartist-research/commit/1fa24ed02f1e4c02cc0a402cb9de31aed9d9caaa). Précontrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/meshrecip_d1_894.py /tmp/trame-d894`. Réserve fermée.
