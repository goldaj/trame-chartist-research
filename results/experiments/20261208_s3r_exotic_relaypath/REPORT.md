# H1-610 · RELAYPATH

Une phrase de 16 heures forme un graphe de plages qui se touchent. Un lien va vers l’avant et saute au plus quatre positions. Le token garde la proportion de nœuds atteignables, la distance et l’atteinte du dernier nœud, puis la moyenne des signes des corps du plus court chemin. La fraction d’atteintes du dernier nœud se lit dans la couverture en agrégat ; au niveau d’un token, elle est binaire. Les marges seules ignorent quels nœuds sont accessibles depuis le premier.

Il existe un chemin complet dans 42 957 / 43 056 fenêtres (99,77 %), contre 17 500 / 43 056 (40,65 %) dans le témoin qui inverse les bougies centrales. **55,643 % vs 55,714 % CUT** et 55,643 % témoin après arrondi, bien que 523 décisions diffèrent du témoin. Écart vs témoin +0,00033 point, IC95 [−0,080 ; +0,075]. L’inversion préserve la population de bougies mais pas la densité du graphe ni la joignabilité ; elle n’est pas un témoin apparié sur ces grandeurs. Le nouveau mécanisme change principalement la représentation, pas le score.

Deux replays identiques et causalité passée ; prix et prédictions par cas privés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.relaypath_h1 exotic610/a`. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/relaypath_h1.py)
