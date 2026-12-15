# VALID : le conflit prix extrêmes/noyau ne sélectionne pas les bonnes bascules

Règle causale et fixe : à chaque heure, si les grands mouvements récents et les autres mouvements pointent dans des directions opposées, utiliser le score du pilote signé ; sinon CUT. Les deux sorties sont gelées comme prévu par le [protocole](PROTOCOL.md). Aucun seuil réajusté.

| BA, 8 759 origines par an | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Bascules sur conflit | 56,598 % | 53,666 % |
| Bascules hors conflit | 56,826 % | 53,579 % |
| Oracle rétrospectif CUT ou signé | 58,193 % | 55,090 % |

Dans le conflit, 51/71 puis 48/61 réparations/dégradations, malgré 4 642 et 4 803 fenêtres d'activation. Le routage améliore très légèrement Brier par rapport à CUT (0,244214 vs 0,244245, 0,248210 vs 0,248218), sans gain de direction. À même nombre de décisions modifiées et mêmes mois/côtés de CUT, 3 792/4 096 et 2 875/4 096 tirages au hasard égalent ou dépassent la règle. Le contraste entre couverture de l'oracle et performance causale montre qu'un désaccord entre formes n'identifie pas à lui seul une meilleure décision. Ni sélection confirmée ni ouverture de la réserve.

Rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-queue/check.py> <pilote-H1-visibilité/check.py>`. [Métriques agrégées](metrics.json).