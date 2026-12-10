# D1-901 · MOT-REPARTI

Sur 1 826 dates communes, **39** ferment, avec seulement **28** exemples de fermeture dans le TRAIN long et **12** dans le récent. La règle donne **52,825 %** contre **54,521 % TWIN**, et le témoin sans coupe **52,876 %**. L’écart global contre TWIN (−1,695 point, IC mensuel [−2,691 ; −0,755]) ne mesure pas l’effet du token : le contexte global est lui-même sous TWIN. La durée seule reproduit le même score global que la règle en TRAIN long. Il n’y a pas assez de fermetures pour prétendre à un score isolé convaincant sur les seules coupes.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/b65f64ffe946659e00740dda378ae606b921db24), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/reparse_d1_901.py /tmp/trame-d901`. Aucun prix ou cas publié, aucune réserve.
