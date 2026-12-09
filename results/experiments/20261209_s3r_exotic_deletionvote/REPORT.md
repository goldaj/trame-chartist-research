# H1-737 · DELETIONVOTE — supprimer, puis recoller

**Pas de gain.** À H+1, 55,607 % contre CUT 55,714 % sur 43 800 origines, écart −0,108 point (intervalle par mois [−0,273 ; +0,051]). 626 corrections, 678 dégradations ; Brier 0,245560 contre 0,245642. Masquer une heure sans recoller donne 55,604 % ; fenêtres intactes 55,614 %, marges seules 55,618 %. Les légers écarts entre témoins ne démontrent rien en faveur de la suppression.

Sur 43 055 des 43 056 lignes ajustées, le candidat change au moins un champ par rapport au masque sans recollement. La dispersion interne moyenne sur les 16 suppressions est 0,032 en unités de longueur normalisée. L'expérience vérifie donc qu'on a vraiment modifié la lecture ; elle ne montre pas que l'on a ajouté un signal de direction. Les 744 lignes sans ajustement restent à CUT.
 
[Protocole](PROTOCOL.md), [agrégats](metrics.json), [outil](../../../research/token_grammar/deletionvote_h1_737.py). Deux exécutions identiques octet pour octet ; contrôle artificiel du recollement et invariance au futur ; aucune réserve consultée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/deletionvote_h1_737.py exotic737/a`.
