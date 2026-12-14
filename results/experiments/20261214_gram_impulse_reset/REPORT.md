# GRAM · La remise à zéro ouvre des reprises que le coût moyen ne peut pas produire

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et exemples](metrics.json)

Parmi 1 679 616 trajectoires de huit pas, 236 196 ont deux blocs successifs avec deux impulsions de chaque signe. Le premier bloc est refusé pour 139 968. À support et frontière identiques :

| Reprise au pas 8 | Cas | Part après refus |
|---|---:|---:|
| Même seuil absolu sans réinitialiser | 0 | 0 % |
| Coût moyen ≤0,5 depuis le départ | 9 072 | 6.48 % |
| Remise à zéro au refus | 57 024 | 40.74 % |
| Remise à zéro, après tri du second bloc | 81 216 | 58.02 % |

Le coût moyen ne repasse que lorsque le premier coût était exactement 2 et le second exactement 0. Tous ses succès sont donc aussi des succès de la remise à zéro ; l’inverse échoue dans 47 952 cas (dont le témoin simple coût 4 puis 1). Le tri ajoute 24 192 reconnaissances au second bloc. Cette différence ne vient ni d’un autre horizon ni d’un redécoupage a posteriori : les deux bras attendent exactement quatre pas après le refus.

Ce test n’établit pas une valeur de marché et ne traite pas les blocs déséquilibrés. Pour un premier diagnostic réel, comparer le redémarrage au témoin à même heure/activité et même nombre d’émissions, avant de chercher un effet sur BTC. Contrôler aussi les seuils de polarité, qui restent dégénérés dans un bloc ne contenant qu’un écart d’amplitude. `node check.js` pour reproduire.
