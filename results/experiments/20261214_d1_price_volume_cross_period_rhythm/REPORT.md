# D1 · Le croisement de rythmes ne sélectionne aucun correcteur

Sur **365 jours** de 2021, le croisement de l’alternance du prix et du déplacement du volume garde **TWIN à 55,698 %** après avoir retenu zéro sur TRAIN. Signal calculé sur les 365 jours, mais aucune décision modifiée. Le prix seul retient également zéro ; volume tourné **55,163 %** (3 réparations, 5 erreurs) ; amplitude à la place du volume retrouve 55,698 % (8 réparations, 8 erreurs), sans changer le verdict expérimental.

Les trois fixtures du précontrôle UTC passent. Trois fenêtres TRAIN restent au repère faute de données complètes, aucune en MONITOR. Six heures de marge avant l’origine ; pas de dates réservées consultées. Ce test n’établit pas l’inutilité des rythmes en général mais écarte ce croisement et ce décodeur sur le lot.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 86400 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).