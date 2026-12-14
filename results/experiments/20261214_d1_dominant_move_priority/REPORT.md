# J+1 · La priorité des mouvements dominants n’apporte pas de gain

Sur les 365 jours de 2021, TRAIN 2020 a retenu une correction nulle pour les trois bras. Le réel et les témoins reproduisent donc exactement TWIN, à 55,698 %. Le signal est non nul sur 287 jours : le score identique provient de la sélection, pas d’une absence de signal calculé.

L’ordre inversé est une **vérification algébrique**, pas une preuve indépendante : il inverse chaque vote et la grille de coefficients est symétrique. Le témoin trié conserve valeurs et signes, mais pas les heures. Il n’est pas à activation identique ; comparer ces bras ne prouve pas isolément la cause du faible résultat. Tous les cas de MONITOR sont conservés. Trois origines TRAIN n’avaient pas une fenêtre complète ; elles gardent la référence sans correction. Le précontrôle UTC passe ses trois cas avant le calcul. Les références 55,698 % (TWIN) portent sur ce lot, pas le score 2017–21 ; aucun score confirmatoire.

Rejouer depuis le dossier d’expérience : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 86400 TRAME_DATA`, avec les empreintes des séries et de la référence gelées dans le code. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).

**Audit de la règle :** le vote se réduit au signe du second mouvement, dès lors que la paire est admissible. L’amplitude n’agit que via le filtre d’égalité pour ce bras. [Démonstration et test exact](../20261214_gram_dominant_vote_sign_quotient/REPORT.md). Les scores ne changent pas.
