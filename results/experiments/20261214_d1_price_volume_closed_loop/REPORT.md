# D1 · La boucle prix-volume change six décisions, sans gain net

Sur **365 jours** de 2021, la boucle prix-volume réalise **55,698 %**, exactement la précision équilibrée de TWIN. Elle corrige **trois** jours et ajoute **trois** erreurs. Intervalle apparié par blocs 7 j [−1,124 ; +1,120] points. Les deux témoins (volume tourné et amplitude plutôt que volume) choisissent un coefficient nul et gardent exactement TWIN.

Le token de boucle est non nul sur tous les jours MONITOR, sans valeur directionnelle établie. Tous les jours restent à l’évaluation ; trois fenêtres TRAIN incomplètes gardent le repère. Précontrôle UTC sur trois cas avant calcul, six heures de marge avant l’origine et aucun accès à la réserve. Le volume est total, non signé par agresseur : ce n’est pas le test d’ordre Bitfinex.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 86400 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).