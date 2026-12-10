# D1-913 · RING-REACH

Sur 1 826 jours, **54,351 %** de précision équilibrée contre **54,521 %** pour TWIN (−0,169 point, IC mensuel apparié [−0,822 ; +0,467] points). 719 fermetures contre 556 pour le retour à l’origine. Ce dernier donne 53,648 %, la durée seule 54,215 %, l’histogramme seul 54,046 %. La nouvelle règle bat ses témoins à apprentissage long, pas TWIN. Même mécanisme qu’à H+1 ; ne pas incrémenter le registre.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/cab721c2267f2de771ac9d739aff31b9fb4916de), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/ringreach_d1_913.py /tmp/trame-d913`. Aucun prix ou cas publié, aucune réserve.
