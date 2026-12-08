# D1-518 · PHASEINHERIT

La position de la plus grande bougie du jour déjà écoulé dicte la phase de découpage du jour suivant. Cette phase est figée avant le premier élément de la fenêtre courante. Les derniers fragments restent tronqués sans mélanger ni dupliquer les extrêmes. La fixture conserve le chemin courant et ne change que la phase héritée.

**51,605 %** contre 54,521 % pour TWIN, 52,165 % pour coupe fixe, 52,309 % pour phase vieille d’une fenêtre de plus. Sur 1 706 jours ajustables, 1 258 phases diffèrent du témoin retardé, mais 86 décisions changent. Le candidat ne bat ni la représentation fixe ni ses marges sans découpage (51,682 %). Écart candidat–TWIN −2,915 points, IC95 blocs mensuels [−4,630 ; −1,305]. Brier candidat 0,247980 vs TWIN 0,247736. Réserve fermée.

Deux replays identiques et causalité testée. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.phaseinherit_d1 daily518/a`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/phaseinherit_d1.py)
