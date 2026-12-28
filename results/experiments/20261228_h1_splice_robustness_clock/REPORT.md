# Robustesse à la perte de variations contiguës · H+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [J+1](../20261228_d1_splice_robustness_clock/REPORT.md).

**Le transfert horaire ne confirme pas de gain.** 18 ajustements, 8 740 heures TRAIN (2018), deux fenêtres DEV de 1 444 heures chacune, 16 SHA Bitstamp vérifiés, pas de raccord du trou octobre. Tous les bras ont les mêmes cibles et origines ; les variations sont représentées sans arrondi en unité entière native. Comparaison témoin local, aucun CUT apparié, aucune réserve.

| Fenêtre | LAST BA | BOTH | ONE | ADJ | ANY2 | CLOCK-LAG | Δ BOTH borne vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55,058 % | 53,818 % | 54,159 % | 54,758 % | 54,443 % | 54,553 % | -2,253 |
| 2019NovDec | 56,932 % | 55,970 % | 56,454 % | 56,552 % | 56,996 % | 56,179 % | -2,111 |

BOTH change 98 et 121 décisions face à LAST (41R57H et 54R67H), bornes négatives contre ONE, ADJ et CLOCK-LAG également. AGE et FIX4 reproduisent chaque décision LAST. ANY2 deuxième fenêtre +1 réponse nette, BA 56,996 %, borne −0,155 pp ; TOKEN-LAG +3 net, BA 57,124 %, borne −0,869 pp. Ne pas sélectionner ces bras sur le même DEV. La différence de frontière n'est pas une amélioration directionnelle.

**Contrôles** : 15 625 fixtures, 93 750 préfixes, parité avec le JS J+1 (5 568/288/3 070 différences de frontière, 10 682/2 262 préfixes incomparables), inversion de signe et décalage d'horloge exactement vérifiés. Deux fichiers de résultats identiques SHA-256 `9dcc8255135ea062809b467974ccdb41e6afb7db0a74a5d387692b6f89ea1531`, chacun sous 60 s, un thread CPU. Aucun 60 % confirmé, aucune promotion.
