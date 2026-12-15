# J+1 — Aligner les motifs intrajournaliers avec deux heures de liberté ne se réplique pas

Le même historique de 24 corps clos est comparé aux 21 plus proches voisins dans TRAIN. L’alignement élastique (DTW) peut décaler localement les motifs de deux heures, sans toucher ni aux premières ni aux dernières bornes ; le témoin euclidien ne décale rien, et le témoin circulaire déplace la coupe de douze heures pour toutes les séquences.

| Période | TWIN | Distance fixe | DTW | DTW rotation 12 h |
|---|---:|---:|---:|---:|
| 2018–19 (730 j) | 51,32 % | 50,51 % | 52,03 % | 49,82 % |
| 2020–21 (731 j) | 56,32 % | 49,96 % | 46,49 % | 49,71 % |

Précision équilibrée. DTW gagne 0,71 point contre TWIN dans le premier lot, avec IC [−4,65 ; +5,76], puis perd **9,82 points** dans le second [−14,80 ; −5,16]. Le Brier est plus mauvais que celui de TWIN dans les deux lots. La hausse de score historique ne justifie donc pas de promouvoir cette tolérance de vitesse ni de retoucher la bande sur ces dates.

Les 24 heures sont exactement celles qui précèdent l’origine, le seuil est appris sur TRAIN et les trois distances utilisent la même suite de corps. Ce résultat n’écarte pas un alignement causal d’un autre type d’événement ; il teste seulement la déformation de la forme horaire brute. Aucune utilisation de la réserve ni résultat financier. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
