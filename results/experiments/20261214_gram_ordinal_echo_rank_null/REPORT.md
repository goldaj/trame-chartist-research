# Écho ordinal : un taux d’émission de 41 % n’est pas une singularité de marché

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes exacts](metrics.json)

Sur les 5 040 ordres équiprobables de sept amplitudes distinctes, chaque paire de triplets répète un motif dans 840 cas (1/6). L’union des trois paires émet dans **2 054 cas (40.754 %)**, contre 42.130 % si on supposait les paires indépendantes. Les deux appariements séparés d’une même cadence peuvent se répéter ensemble : en comptant les cas triples, 328 pour les paires (1–3/4–6) et (2–4/5–7), contre 70 pour chacun des deux autres couples. La première émission se produit au pas 6 dans 840 cas, au pas 7 dans 1 214 cas.

Le [support H+1 réel](../20261214_h1_ordinal_echo_support/REPORT.md), d’environ 40,3 à 41,8 % selon l’année, est proche de ce témoin combinatoire. Cette proximité descriptive ne dit rien sur la distribution conditionnelle des erreurs de CUT : les fenêtres horaires se chevauchent et les rangs réels ne sont pas nécessairement équiprobables.

En gardant les mêmes rangs et signes mais en passant des amplitudes 1…7 à leurs carrés, **8.027 %** des échos actifs changent de polarité, zéro inclus, sans aucun changement de frontière. L’opposition à la somme est 47.331 % contre 49.169 %. Un test sur le marché doit donc dissocier la frontière qui ne dépend que des rangs et la valeur du token qui dépend des écarts. Comparer à front et distance fixes, avec un témoin qui rompt l’association du motif et du déplacement sans changer les dates. Aucun score de prévision, aucune donnée future.

Rejeu : `node check.js`. Le script énumère 262 912 paires ordre × masque de signes lorsque le front strict émet.
