# GRAM — Frontières d’ordre certain de deux fourchettes

Fixture exhaustive de **10 000 chemins** de quatre intervalles intégraux. L’automate à ordre certain émet **9 000** tokens, aucun ambigu. L’automate des milieux émet **25 200** tokens, dont **16 200** (64,29 %) de signe non forcé par les bornes. Pour chaque chemin et les deux codecs, les trois préfixes obtenus indépendamment ne changent jamais après observation du suffixe. Les 100 paires ont aussi passé le test d’équivalence entre émission et existence d’un unique signe strict.

Même chemin des milieux, découpages différents : [0,0], [1,1], [2,2], [3,3] émet trois tokens; [0,0], [0,2], [1,3], [3,3] n’en émet qu’un. Il ne s’agit pas seulement d’ajouter une caractéristique à une bougie. Le prix à payer est moins de frontières, une durée ouverte possiblement longue et aucune garantie de gain prédictif. Le test ne suit pas une distribution réelle. Sur cotations vérifiées, ajouter à l’avance un témoin de fréquence appariée (échantillonnage causal fixé sur TRAIN), mesurer la couverture et garder les cibles CUT/TWIN inchangées.

Reproduction : `python check.py`, bibliothèque standard seulement. [Protocole](PROTOCOL.md). Aucun score BTC ni accès à la réserve.
