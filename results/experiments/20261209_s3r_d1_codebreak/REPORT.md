# D1-737 · CODEBREAK — un changement de mode économise des bits, pas des erreurs de direction

Deux lectures s’opposent : prolonger le dernier signe ou l’inverser. Une clause ferme lorsque passer d’une lecture à l’autre explique suffisamment mieux le préfixe pour payer la position du changement et économiser encore plus de deux bits. La frontière est celle du constat, jamais celle du changement ancien. Sur **590 jours sur 1 826 (32,31 %)**, le seuil est franchi, en moyenne à **15,32 h** après le début du fragment.

| Même MONITOR, 1 826 jours | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Coupe par économie de bits, minute, TRAIN long | 51,639 % |
| Même coupe, TRAIN court | 51,936 % |
| Même règle sur signes H1 directs, TRAIN long | 54,453 % |
| Lecture minute décalée d’un jour, TRAIN long | 54,088 % |
| Heure de preuve fixée à 12 h, TRAIN long | 54,004 % |

Avec 1 433 jours au lieu de 705, le bras principal reste **−2,881 points** derrière TWIN (IC [−4,905 ; −0,835]) ; effet long−court de −0,297 point (IC [−0,786 ; +0,150]). Cette variante minute est écartée. La coupe H1 directe est beaucoup plus proche de TWIN, mais modifie seulement 19 décisions et ne constitue pas un gain sur ce repère. La baisse du coût de codage ne s'est pas traduite en valeur prévisionnelle ici.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/codebreak_d1_737.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/codebreak_d1_737.py d1_737/a`. Or prévu sur support apparié, réserve fermée, aucun ordre.
