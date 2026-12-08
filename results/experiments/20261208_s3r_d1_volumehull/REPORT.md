# D1-366 · VOLUMEHULL : l’horloge d’activité redessine l’enveloppe sans gain

En faisant avancer l’horloge selon le volume plutôt que par heures égales, le nombre de sommets change sur 1 096 des 1 706 jours ajustables (64,2 %). La largeur moyenne de l’enveloppe normalisée est de 0,468, contre 0,474 en heures régulières et 0,480 quand on permute le volume. Les mêmes retours horaires conduisent à une géométrie différente, sans changer l’horloge de la cible.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Enveloppe en temps de volume | 52,902 % | 0,247948 |
| Enveloppe en heures régulières | 53,512 % | 0,247746 |
| Enveloppe avec volumes permutés | 52,826 % | 0,247898 |
| Marges simples | 52,393 % | 0,247860 |

La variante en volume change 145 décisions et perd 1,619 point contre TWIN (IC apparié mensuel [−2,905 ; −0,362]). Elle ne fait pas mieux que les heures régulières et n’a pas d’avantage établi sur le témoin qui désynchronise le volume. Déformation géométrique démontrée, amélioration directionnelle non démontrée.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/volumehull_d1.py), [agrégats](metrics.json). Deux répliques identiques ; collision, invariance d’échelle et garde testées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/volumehull_d1.py daily366/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
