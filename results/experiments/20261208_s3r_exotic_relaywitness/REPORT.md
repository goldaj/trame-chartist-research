# H1-613 · RELAYWITNESS

Nouveau témoin de [H1-610](../20261208_s3r_exotic_relaypath/REPORT.md) : garder exactement le graphe causal des plages, ses arcs et l’accessibilité des 42 957 chemins complets. Seuls les signes intérieurs sont décalés sur le **même** chemin. 30 562 signatures changent sur 43 056 fenêtres ajustées (71,0 %), et 530 décisions par rapport à ce témoin. Le vrai bras reproduit chaque probabilité H1-610 exactement.

**55,643 % vs 55,714 % CUT**, contre 55,559 % avec signes décalés et 55,577 % en géométrie seule. Avance vs décalage +0,084 point, IC95 [−0,035 ; +0,208] ; vs géométrie +0,066, [−0,018 ; +0,153]. Le nouveau contrôle isole mieux l’information de signe, sans établir de gain en direction ni en Brier face à ce témoin.

Fixtures, deux replays identiques et égalité exacte hors du chemin signé ; cas BTC privés, réserve fermée. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.relaywitness_h1 exotic613/a` après H1-610. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/relaywitness_h1.py)
