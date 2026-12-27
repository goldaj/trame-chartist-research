# Transfert horaire du TRAIN disjoint

Protocole avant fit 6e0c6cee0b5ed86c8d98ac5deea3c5f2713de024. 16 SHA vérifiés, 8751 origines TRAIN 2018, 972 par phase ou témoin court. 36 fits uniques, 72 évaluations sur deux fenêtres de 1455 heures distinctes ; deux replays identiques. Stride 9 : huit rendements explicatifs + un futur, sans chevauchement de rendements à l'intérieur d'une phase ; pas d'indépendance présumée.

| Fenêtre | LAST FULL | LAST CONTIG/RANDOM/phases | WORD FULL | WORD phases min–max |
|---|---:|---|---:|---:|
| 2019AugSep | 54,903 % | identités exactes, 0 changement | 54,117 % | 50,029–54,117 % |
| 2019NovDec | 57,119 % | identités exactes, 0 changement | 53,724 % | 49,537–53,692 % |

Contrairement au J+1 (inversions de LAST à effectifs réduits), les douze menus horaires reproduisent rigoureusement le même vecteur LAST sur les deux fenêtres. La taille seule n'inverse donc pas une association horaire dans ce lot. WORD plus sensible, aucune phase n'a de borne descriptive positive vs LAST. Ni amélioration, ni preuve d'indépendance. L'expérience est historique et non indépendante des travaux de sélection ; CUT gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
