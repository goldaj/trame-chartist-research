# H+1 — Compter les grandes amplitudes aide ; leur ordre n’aide pas ici

Sur deux lots de 17 520 heures, comparer une tête roulante d'amplitude à deux contextes causaux de trois heures : motif ordonné, ou simple nombre de mouvements forts. Le sens CUT n'a pas été modifié. Repli roulant sur 3 et 7 origines sans contexte complet.

| Exactitude du token (sens + amplitude) | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence roulante seule | 40,72 % | 33,98 % |
| Trois amplitudes ordonnées | 41,22 % | 34,85 % |
| Nombre d'amplitudes fortes | **41,35 %** | **35,14 %** |

Le décompte améliore la perte logarithmique conditionnelle sur les deux lots (+0,02926 et +0,01002 contre témoin roulant, intervalles mensuels entièrement positifs). L’ordre dégrade cette même perte face au décompte (−0,00268 et −0,00154 de gain, intervalles entièrement négatifs). En exactitude, le gain du décompte est net sur 2020–21 (+1,15 pt, IC [+0,22 ; +2,26]) mais incertain sur 2018–19 (+0,63 pt, IC [−0,20 ; +1,66]). Le décompte dispose de cellules mieux peuplées ; ce test ne sépare pas absence d'effet d'ordre et difficulté à estimer huit cellules.

Le score directionnel CUT reste 57,27 % et 55,31 % sur ces cohortes. Aucun gain directionnel démontré ; réserve fermée. Commande depuis la racine du code TRAME : `PYTHONPATH=. python check.py chemin/vers/base.py` (base épinglée et empreinte de série contrôlées dans le script). Fixture d'alias et d'invariance future réussie. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
