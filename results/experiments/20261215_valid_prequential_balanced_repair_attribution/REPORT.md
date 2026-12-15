# VALID — Le gain en ligne J+1 de 2020 déplace les erreurs entre classes

Audit algébrique des agrégats publiés, sans accès aux prix ou aux lignes individuelles. Le solde vaut réparations moins dégradations ; les deux valeurs se lisent par classe effectivement minoritaire puis majoritaire, pas par direction haut/bas.

| Variante | Solde 2020 : minoritaire / majoritaire | Solde 2021 : minoritaire / majoritaire |
|---|---:|---:|
| J+1, poids égaux | **+19 / −19** | **−11 / −7** |
| J+1, poids fort pour les grands mouvements clos | +20 / −26 | −13 / −7 |
| H+1, poids égaux | −7 / −22 | +60 / −78 |
| H+1, poids fort pour les grands mouvements clos | −23 / +9 | +57 / −81 |

Le +1,63 point de précision équilibrée de J+1 en 2020 est réel pour cette métrique, mais **ne donne aucune direction correcte supplémentaire au total** : 62 réparations compensent exactement 62 nouvelles erreurs. Les corrections ont été transférées vers la classe minoritaire. En 2021, les deux classes reculent. Apparier les origines et examiner les deux rappels séparément, sans changer l’objectif officiel de précision équilibrée. Les modèles en ligne et les témoins comparés sont ceux des rapports parents ; il ne s’agit pas de nouveaux scores ni d’une réfutation générale de l’apprentissage après clôture.

Une seule décomposition par lot concilie les agrégats à la tolérance fixée. Aucun sens de classe ni données individuelles publiés. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [H+1](../20261215_h1_prequential_outcome_amplitude_weights/REPORT.md) · [J+1](../20261215_d1_prequential_outcome_amplitude_weights/REPORT.md).
