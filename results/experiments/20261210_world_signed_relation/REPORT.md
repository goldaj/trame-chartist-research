# WORLD — la relation BTC–or, et non le BTC isolé

On demande au modèle de prédire une relation à quatre états : signes égaux, signes opposés, au moins une variation neutre, aucun nouveau contenu sur au moins un des deux actifs. Sur le même segment exploratoire, sans changer le coefficient :

| Horizon | Relation exacte, indépendance | Relation exacte, couplage | Brier indépendance → couplage |
|---|---:|---:|---:|
| H+1 | 2 022 / 4 416 | 2 258 / 4 416 | 0,62057 → 0,61160 |
| J+1 | 93 / 184 | 98 / 184 | 0,53569 → 0,52814 |

À H+1 c'est +5,34 points par rapport à l'indépendance, **mais** le choix systématique « mêmes signes », majoritaire a posteriori, obtiendrait 2 233 bonnes réponses (et 102 à J+1, au-dessus du modèle). La neutralité reste sous-estimée à H+1 : 1,91 % de masse annoncée, 13,25 % observés. Il ne faut donc pas confondre l'amélioration de la relation avec une bonne calibration en général.

La distribution marginale des symboles BTC ne change pas (écart numérique maximal 3,33 × 10⁻¹⁶). **Une prévision calculée uniquement à partir de cette distribution ne peut pas s'améliorer sous ce couplage seul.** C'est une amélioration exploratoire sur une relation jointe, pas sur la direction du BTC.

Deux exécutions identiques, archives épinglées, aucun fit ni accès réserve. Code : `research/trame_parallel/world_signed_relation.py`.
