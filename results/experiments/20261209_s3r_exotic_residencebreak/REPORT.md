# H1-825 · RESIDENCEBREAK — le cours traverse un niveau où la majorité du chemin reste derrière

Le cours courant et le côté de l’ancre où la courbe a passé le plus de temps s’accordent d’abord. La clause se ferme lorsque le cours change ensuite de côté mais que la majorité du chemin reste du côté initial. Le pivot est observable à cette dernière clôture, sans modifier le passé. En minute, la règle ferme dans **28 248 heures sur 43 800 (64,49 %)** ; en 5 min, **10 255 (23,41 %)**. Le résidu principal ne touche jamais une clause ouverte.

| Même MONITOR, TRAIN long | Délai de fermeture médian | Direction H+1 équilibrée |
|---|---:|---:|
| CUT | — | 55,714 % |
| Résidence minute après accord | 8 min | 55,656 % |
| Première opposition, sans accord antérieur | 7 min | 55,663 % |
| Temps de résidence pondéré par le volume | 8 min | 55,685 % |
| Même règle en 5 min | 25 min | 55,732 % |

Le bras principal est à **−0,059 point** de CUT (IC [−0,138 ; +0,023]) et ne gagne pas avec plus de TRAIN : 55,656 % avec 20 782 fermetures TRAIN contre 55,698 % avec 10 892. Le témoin en 5 min dépasse CUT de **+0,018 point**, mais l’IC descriptif [−0,028 ; +0,062] ne montre pas de gain. Le décodeur global minute reproduit pratiquement le score du bras principal (55,656 %).

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/residencebreak_h1_825.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/residencebreak_h1_825.py exotic825/a`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
