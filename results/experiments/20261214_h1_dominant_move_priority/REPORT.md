# H+1 · La priorité des mouvements dominants n’apporte pas de gain

Sur 8 760 heures de 2021, le candidat fait 53,613 % contre 53,807 % pour CUT : 243 erreurs réparées, 260 ajoutées. Le témoin trié sur amplitude (53,657 %) fait légèrement mieux que le vrai ordre, mais reste en dessous de CUT. Écart apparié du candidat : −0,194 point, quantiles 5 % et 95 % par blocs 24 h [−0,595 ; +0,195] point.

L’ordre inversé est une **vérification algébrique**, pas une preuve indépendante : il inverse chaque vote et la grille de coefficients est symétrique. Le témoin trié conserve valeurs et signes, mais pas les heures. Il n’est pas à activation identique ; comparer ces bras ne prouve pas isolément la cause du faible résultat. Tous les cas de MONITOR sont conservés. Trois origines TRAIN n’avaient pas une fenêtre complète ; elles gardent la référence sans correction. Les références 53,807 % (CUT) portent sur ce lot, pas le score 2017–21 ; aucun score confirmatoire.

Rejouer depuis le dossier d’expérience : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 3600 TRAME_DATA`, avec les empreintes des séries et de la référence gelées dans le code. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).

**Audit de la règle :** le vote se réduit au signe du second mouvement, dès lors que la paire est admissible. L’amplitude n’agit que via le filtre d’égalité pour ce bras. [Démonstration et test exact](../20261214_gram_dominant_vote_sign_quotient/REPORT.md). Les scores ne changent pas.
