# GRAM — La géométrie finale d’un arc n’est pas sa version en direct

Sur 6 561 trajectoires entières à huit incréments, recalculer la droite ouverture–dernier point a réécrit **28 644 signes déjà attribués, sur 137 781 comparaisons** (20,79 %). Parmi eux, **7 202** sont passés directement de positif à négatif ou inversement (5,23 % de toutes les comparaisons). 6 494 trajectoires sur 6 561 ont au moins une réécriture.

| Encodage | Signes déjà émis modifiés | Désaccord avec la corde finale |
|---|---:|---:|
| Corde recalculée | 28 644 / 137 781 | 0 / 45 927 |
| Pente fixée à la première barre | 0 / 137 781 | 29 720 / 45 927 |
| Pente déduite jusqu’à la barre précédente | 0 / 137 781 | 28 454 / 45 927 |

Même préfixe 0→1→1 : le point 1 est initialement au-dessus de la corde. Une fin à −2 le garde au-dessus ; une fin à +4 le fait passer en dessous. Aucun parseur ne peut attribuer au point 1 son **signe final** sans délai, de manière générale. La construction D1 reste causale parce que toute la journée d’entrée est terminée ; une version M1 qui annote le passé avec la corde finale ne l’est pas. Deux solutions possibles, à distinguer : émettre tard une annotation de fenêtre close, ou bien émettre en continu un **autre alphabet**, figé, qui ne prétend pas retrouver les mêmes arcs.

Fixture et comptage exacts (`python check.py`). [Protocole](PROTOCOL.md) · [Résultats](results.json) · [Application D1](../20261216_d1_chord_arc_token/REPORT.md). Aucun test de marché ni réserve lue.
