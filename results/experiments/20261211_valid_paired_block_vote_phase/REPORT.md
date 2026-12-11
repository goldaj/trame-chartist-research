# VALID · Égalités et symétries du vote d’agrégation en deux phases

[GRAM](../20261211_gram_paired_block_vote_phase/REPORT.md). Rejoué la fermeture sur 65 536 mots avec priorité neutre, à la première lettre d'une paire neutre, ou à la dernière. Deux replays identiques et concordance sur le cas neutre.

- Parmi **364** clôtures neutres, 188 sont au même instant avec le premier bris, 196 avec le dernier, **136 dans les deux cas (37,36 %)**. Ces 136 sont précisément celles sans paire adjacente de somme nulle avant fermeture : la plupart des événements nominaux dépendent du traitement d'égalités créées par la quantification.
- Inverser les signes conserve la frontière de toutes les suites, mais retourne la polarité. Inverser un préfixe pair conserve chacun de ses deux votes exactement (paires et singletons permutés dans leur phase). Inverser **la fenêtre entière avant décision** compare des suffixes plutôt que les préfixes d'origine : 728 fenêtres changent de frontière. Ne pas traiter les deux opérations comme le même témoin.

Avant fit, comparer sur même support : filtre robuste aux deux conventions, durée et polarité masquée. Si le filtre n'a pas 40 fermetures TRAIN, constater la limite et ne pas modifier la définition. Aucune mesure de marché.

[Code](../../../research/trame_parallel/valid_paired_block_vote_phase.py) · [Métriques](metrics.json).
