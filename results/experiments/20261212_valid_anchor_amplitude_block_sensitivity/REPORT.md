# VALID — Les contributions opposées ne dépendent pas du découpage de l’incertitude

Mêmes 43 800 origines H1 et neuf cellules. Bootstrap bornes simultanées descriptives (Bonferroni neuf cellules **par** découpage) en points de précision équilibrée.

| Cellule | Contribution | 262 semaines UTC | 60 mois | 20 trimestres |
|---|---:|---:|---:|---:|
| Petite amplitude, signe stable | −1,145 pp | [−1,471 ; −0,819] | [−1,469 ; −0,840] | [−1,460 ; −0,777] |
| Petite amplitude, signe sensible | +1,245 pp | [+1,102 ; +1,392] | [+1,098 ; +1,390] | [+1,087 ; +1,386] |
| Grande amplitude, signe stable | +1,009 pp | [+0,566 ; +1,475] | [+0,518 ; +1,546] | [+0,404 ; +1,604] |

Les trois signes attendus restent séparés de zéro, même au trimestre. Les cas sensibles intermédiaires et grands sont aussi positifs dans cette décomposition ; les quatre autres cellules ont des bornes qui contiennent zéro aux trois tailles. La contribution n’est pas concentrée sur une poignée de décisions à l’échelle de l’historique. Cela reste une relecture du même marché, notamment de classifications construites avec l’issue et non des variables de prévision. Il ne faut ni généraliser la confirmation à d’autres données, ni conclure à un effet causal du carnet, ni router à partir de ces groupes.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [diagnostic gelé](../20261212_valid_h1_anchor_amplitude_cross/check.py) renommé `cross_input.py`, mêmes imports. [Protocole](PROTOCOL.md).
