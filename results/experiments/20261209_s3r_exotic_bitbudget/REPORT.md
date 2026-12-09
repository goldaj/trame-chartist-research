# H1-751 · BITBUDGET — une phrase se ferme quand elle a dépensé ses huit bits

**55,658 %**, contre 55,637 % en coupe fixe, 55,605 % avec le dictionnaire tourné, et CUT 55,714 % sur 43 800 origines. Écart face à CUT −0,056 point, intervalle par mois [−0,222 ; +0,107]. Brier 0,245555 contre 0,245642 ; 696 corrections, 725 dégradations. L'avance nominale sur les deux témoins est compatible avec zéro.

Décompte moyen des phrases fermées en 16 heures sur les origines ajustables : **4,866**, 5,221 pour le dictionnaire tourné, 4 exactement pour les coupes fixes. La durée diffère entre bras : le contraste ne peut pas attribuer une avance à la rareté indépendamment du rythme. Pas de réécriture après une fermeture dans la fenêtre ancrée. Le budget de huit bits est déclenché par la rareté définie la veille ; aucun motif futur ne compte dans le bout de phrase ouvert.

[Protocole](PROTOCOL.md), [mesures et histogrammes](metrics.json), [outil](../../../research/token_grammar/bitbudget_h1_751.py). Fixture de collision de rythme et stabilité du préfixe, double replay exact ; 744 replis CUT, aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bitbudget_h1_751.py exotic751/a`.
