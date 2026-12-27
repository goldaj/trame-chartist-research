# Identité et recouvrement des états relatifs d'un token monde

[Protocole préalable](PROTOCOL.md), `2860e25f289112e4467f8e02266f5120c77407cf`. 8 188 configurations binaires, 180 224 contrôles d'états, 5 434 intersections cible-paire exactes, n=2..12. Deux sorties identiques.

## Lemme

Soit S la somme des signes u_i∈{0,1}. Le token relatif de la cible i est x_i=(u_i,S−u_i). Pour un état fixé (a,k), x_i=(a,k) si et seulement si S=a+k et u_i=a. Donc dans une configuration ayant S=a+k, le nombre de cibles activées est S si a=1, n−S si a=0, sinon aucune. Toutes les cibles peuvent être simultanément activées par un seul état seulement si les signes sont tous égaux et l'état est l'unanimité correspondante.

Pour une cible, fixer son signe a laisse k hausses parmi n−1 pairs : C(n−1,k) configurations. Pour deux cibles dans ce même état, leurs signes sont tous deux a, il reste k−a hausses parmi n−2 : C(n−2,k−a). Convention hors domaine =0. La symétrie par complément donne l'intersection des états baissiers et haussiers opposés. Les ratios suivants sont **combinatoires sous pondération uniforme des configurations**, pas des fréquences empiriques.

| n | Signe propre a | Hausses parmi les pairs k | Configurations par cible | Intersection 2 cibles | Jaccard uniforme |
|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 1 | 1 | 100.00 % |
| 3 | 0 | 1 | 2 | 1 | 33.33 % |
| 3 | 0 | 2 | 1 | 0 | 0.00 % |
| 3 | 1 | 0 | 1 | 0 | 0.00 % |
| 3 | 1 | 1 | 2 | 1 | 33.33 % |
| 3 | 1 | 2 | 1 | 1 | 100.00 % |
| 4 | 0 | 0 | 1 | 1 | 100.00 % |
| 4 | 0 | 1 | 3 | 2 | 50.00 % |
| 4 | 0 | 2 | 3 | 1 | 20.00 % |
| 4 | 0 | 3 | 1 | 0 | 0.00 % |
| 4 | 1 | 0 | 1 | 0 | 0.00 % |
| 4 | 1 | 1 | 3 | 1 | 20.00 % |
| 4 | 1 | 2 | 3 | 2 | 50.00 % |
| 4 | 1 | 3 | 1 | 1 | 100.00 % |

**Implication :** le nombre de sélections d'un état peut être identique entre cibles sans identité de masques (p.ex. avec un unique haussier, l'état propre haussier n'active qu'une cible). Pour les états unanimes, le masque est rigoureusement le même chez tous les actifs d'un panel synchronisé ; on ne dispose pas de n confirmations indépendantes. Les prédictions et erreurs peuvent néanmoins différer parce que les experts et labels cibles diffèrent. Aucune affirmation que le masque appris par un modèle particulier est effectivement l'un de ces états ; ne pas déduire les paramètres ajustés à partir des fréquences. Cette propriété impose contrôle des recouvrements et dépendances avant toute conclusion de transfert.

[Code](run.js) et [résultats synthétiques](metrics.json), aucune donnée de marché, aucun fit ni taux de prévision, réserve fermée.
