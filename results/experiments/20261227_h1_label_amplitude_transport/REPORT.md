# Transport H+1 de pondération d'amplitude du label TRAIN

Protocole avant fit 82ac5b17cf067c4c8f4fa1f73e542a3a0a9c478c. 16 SHA, deux replays identiques, 45 fits uniques et 90 évaluations. FULL 8751 et semestres appariés 4335 chacun ; mêmes deux fenêtres DEV de 1455 heures chacune, masse par classe conservée, aucun poids label test.

| Menu TRAIN | Orientation LAST uniforme | Grands | Petits | Retard | Rotation |
|---|---:|---:|---:|---:|---:|
| FULL | -12,413 pp | -12,181 pp | -12,663 pp | -15,073 pp | -12,072 pp |
| OLD | -12,327 pp | -11,910 pp | -12,763 pp | -13,424 pp | -12,610 pp |
| NEW | -12,550 pp | -12,011 pp | -13,081 pp | -15,890 pp | -11,759 pp |

Les 15 modèles LAST donnent rigoureusement le même vecteur directionnel, 54,903 % et 57,119 % selon fenêtre. Les 30 évaluations LAST et 24 variantes pondérées par rapport aux trois uniformes appariés ne modifient aucune décision. Contrairement à J+1 TRAIN depuis2012, le contraste horaire est fortement négatif dans tous les cas (au plus proche de zéro −11,759 pp). La stabilité d'une orientation ne démontre ni indépendance ni amélioration du score. Tous les bras BAG/WORD échouent à avoir simultanément des bornes positives vs uniforme et rotation sur l'une ou l'autre fenêtre ; aucune promotion. Diagnostics de pondération, pas de conclusion de rentabilité, CUT gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
