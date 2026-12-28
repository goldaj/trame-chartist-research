# Opposition écart-corps : l'horloge est un test de contraste sur le net

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 4 225 couples de cumuls entiers et 74 674 mots synthétiques, 701 140 contrôles (incluant l'implication conditionnelle de signe). Pour N=G+B et D=G−B, D²−N²=−4GB. Donc GB<0 équivaut exactement à |D|>|N| ; les deux horloges ne sont qu'un changement de coordonnées. Quand il y a opposition, sign(D)=sign(G). Les inverses G=(N+D)/2 et B=(N−D)/2 exigent même parité pour des valeurs entières.

**Les signes de N et D seuls ne suffisent pas à reconnaître la fermeture.** Quatre cellules (N≠0, D≠0) sur neuf ont à la fois opposition et non-opposition. Par exemple G=2,B=−1 et G=1,B=0 donnent N>0,D>0, mais seul le premier déclenche après longueur minimale. Le rapport de magnitudes est nécessaire ; si l'on encode seulement les signes, on perd le motif qui a déclenché. Pour N=0 et D≠0, opposition certaine ; D=0 implique absence d'opposition.

| Alphabet de chaque canal | Mots | DYNAMIC plus précoce | SIGN-ONLY plus précoce | Même première fermeture ou absence |
|---|---:|---:|---:|---:|
| −1,0,1 (longueur5) | 59 049 | 0 | 0 | 59 049 |
| −2,−1,0,1,2 (longueur3) | 15 625 | 2 384 | 416 | 12 825 |

Le signe seul et la magnitude ne donnent pas un ordre global des frontières. Témoins (couples abstraits) : [(2,−2),(−1,−2),(−2,−2)] DYNAMIC plus tôt, [(1,2),(1,−2),(−2,−2)] SIGN-ONLY plus tôt. Dans les deux alphabets, les neuf groupes de signes finaux peuvent correspondre à différentes premières fermetures. Fréquences purement combinatoires, pas de prix de marché. Pas de preuve de gain ni nouveau backtest ; pas de réserve ouverte.
