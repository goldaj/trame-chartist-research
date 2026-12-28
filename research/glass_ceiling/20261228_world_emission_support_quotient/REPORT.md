# Quotient des possibilités d'émission des pairs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/5cf4d982b78bca4c268cc39f3ee5b3116ba8fd80/research/glass_ceiling/20261228_world_emission_support_quotient/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

Pour chaque pair, trois événements E et deux directions réalisables. Abstraire en trois masques à deux bits (0 impossible, 1 non-hausse, 2 hausse, 3 les deux). Chaque direction doit être possible dans au moins un E. Il y a 49 masques abstraits par pair (64−8−8+1), donc 117 649 triples ordonnés examinés. C'est une enveloppe des grammaires, pas un certificat que chaque masque est atteignable par une trajectoire réelle.

Soient U,D les nombres cumulés de couples possibles pour hausse et non-hausse, A=U−D et S=U+D. Donc U=(S+A)/2, D=(S−A)/2. Puis E le nombre d'événements possibles (chaque événement existe avec une ou deux directions), X le nombre exclusif à une direction. X=2E−S, et A=X_up−X_down, d'où X_up=(X+A)/2, X_down=(X−A)/2. Ces identités et les bornes K≤X≤3K sont validées sur tous les triples. K est le nombre de pairs ayant un événement direction-exclusive.

| Codage | Nominal | Enveloppe réalisable abstraite |
|---|---:|---:|
| A,S | 169 | 49 |
| A,S,E | 1 183 | 130 |
| A,S,E,K | 4 732 | 212 |

La première ligne s'explique par U,D appartenant chacun à 3…9, 49 couples, tous présents dans cette abstraction. Par conséquent le précédent JOINT nominal 1 352 (8 états COUNT × 169) n'admet au plus que 392 (8×49, sans contrainte supplémentaire de COUNT). 36 des 49 couples (A,S) ont plusieurs E possibles : E n'est pas redondant. K n'est pas non plus déterminé par (A,S,E). Exemple A=−1,S=7,E=5 : masques [0,0,3], [0,0,3], [1,1,2] donnent K=1 ; [0,0,3], [0,1,2], [0,1,3] donnent K=2. Il faut donc distinguer un nombre total d'événements exclusifs de leur répartition par actif.

Cette réduction est uniquement une équivalence de représentation du support. Elle ne modifie aucune décision de marché ici et ne garantit pas qu'un prior restreint améliore le score. Les précédents essais de prior légal et de masque sont négatifs ; ne pas réajuster sur les mêmes dates. Diagnostic synthétique, aucune réserve ouverte.
