# H1-747 · SUFFIXINHERIT — le mot rare hérite, mais son signal se dégrade

**55,183 % contre CUT 55,714 % sur 43 800 origines** : −0,531 point, intervalle par mois [−0,897 ; −0,169]. 3 023 corrections et 3 247 dégradations ; Brier 0,246285 contre 0,245642. La feuille plate avec zéro par défaut donne 55,648 %, la moyenne des profondeurs 55,618 %, et l'arbre lu en sens inverse 54,886 %. Le contraste descendant ne bat pas non plus le modèle plat à budget d'observations égal.

La feuille de longueur quatre est absente dans 25 177 des 43 056 fenêtres ajustables (58,47 %). L'héritage donne bien une sortie dans ce cas ; il applique donc beaucoup plus de corrections (6 270 décisions changées contre 882 pour la feuille plate). Cette différence est réelle mais nuit à la direction. Le fait qu'un suffixe plus court existe ne signifie pas que son effet persiste dans tous ses prolongements.

[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/suffixinherit_h1_747.py). Fixture de suffixes non vus, causalité de la fenêtre et double replay exact ; 744 replis CUT, aucune réserve consultée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/suffixinherit_h1_747.py exotic747/a`.
