# GRAM · Le sens du déplacement ne dit pas qui reçoit le plus

Sur 3 721 paires de compositions fictives à ratio constant (2), le but est de retrouver les plus grands gagnants et perdants de l’allocation, avec égalités explicites.

| Alphabet de transition | Observations distinctes | Paires dont l’issue est certaine |
|---|---:|---:|
| Ratio global | 1 | 0 |
| Signe de la part dealers | 3 | 0 |
| Signe dealers + fraction totale déplacée | 25 | 61 (1,64 %) |
| Signes des trois catégories + fraction totale déplacée | 91 | 1 429 (38,40 %) |

La quantité minimale redistribuée est la demi-somme des écarts absolus entre parts. Doubler tous les montants conserve les tokens. Exemple ambigu : passer de (0,4,8) à (1,6,5) ou à (2,5,5) redistribue trois unités, avec les mêmes signes (+,+,−). Mais le principal gagnant diffère. Même le dernier alphabet peut confondre jusqu’à trois issues compatibles.

Conséquence pour un token monde : conserver les **trois déplacements de part** ou un rang explicite avec ses égalités lorsque cet ordre est important. Le ratio global ne les reconstitue pas. Cela décrit une représentation ; pas de signal BTC testé. [Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes](results.json), commande `node check.js`.
