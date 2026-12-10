# D1-935 · MÉMOIRE DE PILE À FRONTIÈRE CONSTANTE

Mêmes **150 clôtures**, sur **1 826 dates**. Le modèle complet donne **54,334 %** contre **54,063 %** pour le token original, **53,961 %** pour la durée seule, et **54,521 % TWIN**. IC de l'écart à TWIN en long : **[−0,898 ; +0,497] point**. En court, le complet donne **52,812 %**, l'original **52,592 %**.

L'aire physique et la profondeur maximale donnent **exactement les mêmes directions** que le modèle complet, dans les deux entraînements. Le détail des attentes par famille ne change donc aucune décision au-delà de ces deux champs dans ce test. Par rapport à l'original, sept décisions changent en long et quatre en court. Ce n'est pas une nouvelle grammaire de frontière.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/7647fd75419c0c4a06432f51e2487aac08776c12), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/stackmemory_d1_935.py /tmp/trame-d935`. Aucun prix ou cas publié, aucune réserve.
