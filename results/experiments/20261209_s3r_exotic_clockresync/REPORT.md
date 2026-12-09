# H1-828 · CLOCKRESYNC — deux horloges retrouvent le même mot

L’horloge civile écrit un signe à chaque minute ; l’autre n’écrit qu’au passage d’un volume supérieur à la médiane de référence et mesure le mouvement depuis son propre tic précédent. Le premier trigramme commun ne ferme que si un désaccord a déjà été observé. En minute, la condition ferme **37 082 fenêtres (84,66 %)** et sa médiane passe de 7 à **14 minutes** par rapport au premier accord seul. Le 5 min ne ferme que 2 752 fenêtres (6,28 %), avec moins d’occasions de construire deux trigrammes.

| Même MONITOR, 43 800 origines, TRAIN long | Direction H+1 équilibrée |
|---|---:|
| CUT | 55,714 % |
| Resynchronisation, activité minute | 55,629 % |
| Premier trigramme commun | 55,664 % |
| Une minute sur deux sans mesure d’activité | 55,608 % |
| Activité retardée d’une minute | 55,719 % |
| Mécanisme en 5 min | 55,719 % |

Le bras principal est **−0,086 point** sous CUT (IC [−0,185 ; +0,011]), avec 302 décisions modifiées. Avec 27 325 fermetures TRAIN au lieu de 14 271, le résultat ne s’améliore que de +0,006 point (IC [−0,058 ; +0,066]). Les témoins n’établissent pas de gain. Dans le bras principal, CUT reste intact si la clause ne ferme pas.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/clockresync_h1_828.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/clockresync_h1_828.py exotic828/a`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
