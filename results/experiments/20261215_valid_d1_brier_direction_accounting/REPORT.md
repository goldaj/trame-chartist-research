# VALID : les probabilités s’améliorent souvent là où le signe ne change pas

Décomposer Brier sur trois variantes J+1 réexécutées à l'identique, dates et TWIN identiques, 366 et 365 origines. Gain positif = perte de Brier en moins par rapport à TWIN. Chaque contribution est divisée par **toutes** les origines, pas seulement celles de la catégorie ; les quatre composantes reconstituent exactement la différence totale.

| Variante | Année | Gain total ×10⁴ | Gain sur décisions inchangées ×10⁴ | Gain des bascules ×10⁴ |
|---|---:|---:|---:|---:|
| Poids des grands mouvements | 2020 | 9,422 | 7,582 | +1,840 |
| Surprise de volume | 2020 | 6,417 | 1,782 | +4,635 |
| Interaction âge ouvré | 2020 | 8,862 | 9,533 | −0,671 |
| Poids des grands mouvements | 2021 | 2,773 | 7,337 | −4,564 |
| Surprise de volume | 2021 | 1,641 | 8,128 | −6,486 |
| Interaction âge ouvré | 2021 | 2,093 | 0,963 | +1,130 |

Les cas **inchangés** contribuent positivement dans les six comparaisons. Dans chacune, les décisions stables et correctes bénéficient en Brier, alors que les décisions stables mais fausses perdent sur ce critère. En 2021, les bascules du volume et des poids **effacent** la majeure partie de l'avantage probabiliste. Un contrôle rétablit TWIN sur toute bascule : il conserve exactement les décisions TWIN, mais conserve les gains Brier listés dans la colonne « inchangées ». Cela explique la dissociation, sans prouver une calibration meilleure dans tous les cas et sans sélectionner après coup les cas justes. Toutes les catégories de vérité sont des diagnostics, pas des variables du sélecteur. Aucun accès réserve. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-poids> <pilote-volume> <pilote-age> <pilote-phase>`.