# H1-783 · RELAYBRACKET

La règle ferme les inversions communes une seule fois et conserve les restes récents plutôt que d'inventer une confirmation future. Sur les fenêtres ajustées (43 056, avec chevauchements), elle compte 44 934 paires simultanées, 52 882 initiées par le corps et 39 298 par la mèche. 30 886 fenêtres (71,73 %) ont encore un fragment ouvert. Ce décompte n'est pas une preuve de causalité entre couches.

| Variante | Exactitude équilibrée sur 43 800 origines | Corrections / dégradations |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Relais typé | 55,665 % | 427 / 449 |
| Relais sans identité | 55,660 % | 409 / 434 |
| Inversions de mèche tournées | 55,636 % | 432 / 468 |
| Marges seules | 55,764 % | 315 / 294 |

Conserver l'identité change 513 décisions face au témoin sans identité, mais seulement +0,005 point brut (IC mensuel [−0,090 ; +0,099]). Écart du candidat à CUT −0,049 point (IC [−0,193 ; +0,085]) ; Brier 0,245643 contre 0,245642 CUT et 0,245632 pour les marges. La hausse brute des marges est un contrôle exploratoire, pas un modèle confirmé. La règle des relais ne démontre aucun gain.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/relaybracket_h1.py) · [Métriques et empreintes](metrics.json). Deux relectures CPU identiques (1,29 et 1,10 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.relaybracket_h1 exotic783/a`, puis `b`. Appariement, expiration, suffixe ouvert, invariance au futur vérifiés. Réserve fermée ; prédictions individuelles privées.
