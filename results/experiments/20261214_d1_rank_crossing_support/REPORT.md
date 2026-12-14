# J+1 · Les croisements ordonnés sont presque tous inobservables à 2 h

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](metrics.json)

Sur **1 823 fenêtres complètes** des origines TWIN 2017–2021, **1 818** rencontrent un changement multiple entre deux rangements consécutifs avant de pouvoir émettre. Une égalité et deux signes non résolus bloquent les autres cas. Seules **deux fenêtres** donnent un retour admissible (2017 et 2020) ; aucune n’a de polarité non nulle ni ne diffère du témoin trié. Le précontrôle UTC sur marqueurs a réussi.

Le [cas synthétique](../20261214_gram_rank_crossing_matrix/REPORT.md) prouve qu’un ordre effectivement observé peut produire des tokens distincts. Il ne prouve pas qu’un chemin entre deux clôtures soit connu. Si les trois vitesses changent simultanément de rang dans l’échantillon, imposer un ordre de swaps fabriquerait un jeton. L’échantillon en 2 h et la règle stricte ne donnent pas assez de support ; ne pas ajuster de prévision. Étapes possibles : vérifier au pas plus fin avec le même contrat causal, ou ne conserver que les propriétés qui restent valides pour tous les ordres compatibles. Aucune valeur unitaire, aucun label, aucune réserve.
