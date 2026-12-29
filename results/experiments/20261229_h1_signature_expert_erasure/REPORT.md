# H+1 — Cinq experts peuvent suffire à reproduire le routeur, pas à l'améliorer

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 22 scores (10/10 BA anciennes exactement reproduites,12 nouvelles),4 oracles diagnostiques. 16 SHA, 956 fixtures dont 768 effacements, 364 préfixes, deux replays octet pour octet identiques (SHA-256 sortie 063498f7eb5b5b970cec752b322185c1fd80c2adb477e2631840999f148ca48b). 4 215 TRAIN, 2 208 CAL-A et 2 208 CAL-B, 1 335 TEST par fenêtre. Pas de modification des seuils.

| Fenêtre | LAST | EXACT | COARSE | ANY | ALL | MAJ | ROT-MAJ | Oracle MAJ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 53,129 | 54,954 | 52,971 | 54,954 | 53,129 | 54,954 | 57,813 |
| 2019NovDec | 57,019 | 57,844 | 57,019 | 58,172 | 57,019 | 57,844 | 57,019 | 60,810 |

Les six projections ont respectivement 4/4/3/0/2/2 cellules qualifiées, et zéro dans le témoin rotation. Une projection sans aucune cellule suffit à désactiver intégralement ALL/EXACT-ALL. MAJ reproduit **exactement** EXACT dans les deux fenêtres (101 et 90 bascules, aucune différence contre EXACT) : le consensus ne fournit pas de nouvelle décision. ANY ajoute 19 et 22 bascules, baisse à52,971 % contre54,954 LAST en première fenêtre (45R75D) et atteint58,172 % contre57,019 LAST ensuite (63R49D,b.−0,204 pp). Son écart avec EXACT a aussi une borne négative (−0,207 pp récent). ROT n'a aucune bascule, budget non apparié. Même un oracle MAJ parfait ne dépasse que 57,813 % première, 60,810 % seconde ; la borne théorique n'est donc pas suffisante et la sélection réelle échoue. Résultat cohérent avec l'échec de transport J1, ne pas choisir après coup le seuil ANY ou augmenter les projections. CUT gelé descriptif, aucun gain confirmé ni réserve ouverte.

Rejeu sur les quatre dossiers horaires qualifiés identiques au parent : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py DOSSIER_2018_S1 DOSSIER_2018_T3 DOSSIER_2018_T4 DOSSIER_2019`.
