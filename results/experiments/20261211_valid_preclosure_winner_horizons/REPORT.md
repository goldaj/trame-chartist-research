# VALID — Pourquoi le choix de parseur échoue à trois pas

Sur **28 états non terminaux** atteignables après au moins deux lettres, les deux parseurs peuvent gagner strictement dans **les 28** avec trois (ou quatre) lettres de futur théorique. La simultanéité n’est donc pas responsable de l’échec. En ramenant l’horizon à deux, **6 états** excluent l'autre gagnant et l'égalité, mais n’obligent pas à la fermeture ; à un pas il y en a **16**. Aucun état ne force effectivement une fermeture unique dans toutes ses continuations aux quatre horizons examinés.

La variante testable à deux pas signifie « seul gagnant possible en cas de fermeture », et non « certain de fermer ». Les six états, leurs témoins un pas, proximité et majorité sont entièrement fixés par cette analyse, sans regarder le BTC. Aucune prédiction marché dans cet audit.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_preclosure_winner_horizons.js).
