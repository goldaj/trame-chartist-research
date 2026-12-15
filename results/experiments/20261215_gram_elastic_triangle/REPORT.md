# GRAM · La ressemblance élastique ne définit pas une distance métrique

Deux motifs peuvent sembler proches d'un troisième sans être proches l'un de l'autre. Avec la règle élastique de l’[essai J+1](../20261215_d1_elastic_analog_match/REPORT.md), la distance de `--++--` à `++--++` vaut **256 unités**, alors que passer par `-++--+` coûterait **56 + 56**. La règle n’obéit donc pas à l’inégalité triangulaire, même avec une pénalité positive et un décalage d’au plus un bloc. Les distances sont symétriques et nulles uniquement pour des mots identiques sur cette fixture.

| Règle | Violations sur 124 992 triangles testés |
|---|---:|
| L1 à horloge fixe | 0 |
| Alignement élastique pénalisé, bande d’un pas | 7 690 (6,15 %) |
| Alignement élastique pénalisé, sans bande | 8 256 (6,61 %) |
| Édition sans bande et à coût explicite | 0 |

L’élasticité donne un plus proche voisin unique sur 4 des 64 mots; avec les coûts choisis la distance d’édition en donne six ex æquo à chaque fois, comme L1. Ce n’est donc pas un remplacement qui préserverait le même voisinage. Conséquence pratique : n’utiliser un index qui élague les voisins par l’inégalité triangulaire qu’avec une distance pour laquelle cette propriété est garantie. Une recherche exacte reste valable avec la distance élastique; la faiblesse du score J+1 ne peut pas être imputée à un tel élagage puisque l’essai évaluait chaque voisin.

[Protocole](PROTOCOL.md) fixé au commit `62063c2fb8938219538811fe423f0ba1c4eec83b`. Test exhaustif sur 64 mots binaires de six pas, coûts entiers par facteur 150. `python check.py`, [comptes](metrics.json), [code](check.py). Aucun prix, prévision ou accès à la réserve.