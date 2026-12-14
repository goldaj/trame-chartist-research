# D1 · Les horloges d’erreur ajoutent deux erreurs et n’en réparent aucune

Sur **365 jours** de 2021, l’écart d’âge entre dernières erreurs haussière et baissière obtient **55,136 %**, contre **55,698 %** pour TWIN. Deux décisions changent, toutes deux dans le mauvais sens. L’intervalle apparié atteint zéro. Les témoins par comptage et par chronologie inversée choisissent zéro sur TRAIN et gardent exactement TWIN.

Les trois cas de précontrôle UTC passent. La fenêtre compte 48 jours, avec une journée de marge vis-à-vis de l’origine. Cinq perturbations de résultats non encore observables n’ont changé aucun état antérieur. 1 412 origines TRAIN sur 1 461 et tous les jours MONITOR sont admissibles ; neutralité ailleurs, pas d’abstention. L’absence de gain ne tranche pas d’autres décodeurs, mais écarte cette correction simple sur ce lot. Réserve intacte.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py TWIN.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).