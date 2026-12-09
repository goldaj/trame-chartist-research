# H1-752 · GRAMMARINNOVATION — séparer le corps attendu du corps inattendu

**55,357 % contre CUT 55,714 % sur 43 800 origines** (−0,357 point, intervalle par mois [−0,631 ; −0,090]). 2 051 corrections, 2 209 dégradations ; Brier 0,246087 contre 0,245642. Corps brut 55,317 %, corps brut écrêté 55,319 %, innovation sans écrêtage 55,351 %, contexte seul 55,340 %. Les contrastes entre encodages ne permettent pas d'attribuer un gain à la représentation de l'innovation.

Mèches actuelles et contexte la veille reconstruisent un peu mieux les corps que la moyenne TRAIN : erreur quadratique 0,179707 contre 0,181452 (−0,96 %). 25,64 % des quatre résidus moyens sont écrêtés sur les origines ajustables. On obtient donc un petit gain d'une tâche de grammaire qui ne transfère pas à la prévision de direction. Les origines de fit de reconstruction précèdent et ne rencontrent pas celles de fit du décodeur ; les fenêtres brutes voisines peuvent se chevaucher près de cette frontière.

[Protocole](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/grammarinnovation_h1_752.py). Tests synthétiques et causalité, deux replays exacts, aucune réserve consultée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/grammarinnovation_h1_752.py exotic752/a`.
