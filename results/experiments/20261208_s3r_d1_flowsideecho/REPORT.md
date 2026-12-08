# D1-516 · FLOWSIDEECHO

Mesure si la pression acheteuse ETH/BTC d’une clause de quatre heures se retrouve dans la clause suivante BTC/USDT, en accord ou non avec le corps Bitstamp. Deux contrôles séparent sens de l’écho et simple simultanéité. Les volumes de devises différentes ne sont pas additionnés. Archives spot épinglées au [contrôle H1-601](../20261208_s3r_exotic_flowtriangle/REPORT.md), cohortes fixées. 723 jours de support, 606 ajustés, deux heures de marge avant l’origine quotidienne. Horodatage des barres, pas garantie de réception réelle.

**54,190 % contre 54,521 % pour TWIN.** Sur les 606 jours comparables : 54,612 % candidat, 55,629 % TWIN, 54,546 % marges, 53,548 % simultané et 52,798 % ordre inversé. Différence candidat contre TWIN −1,017 point, IC95 [−4,794 ; +2,432] ; contre inversion +1,814 point [−0,646 ; +4,413]. Les 606 mots changent, 41 décisions changent contre inversion. Brier sur support 0,246230 vs 0,247094 TWIN ; cela n’établit pas de gain directionnel.

Fixtures passées, deux exécutions identiques des métriques et fichiers privés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.flowsideecho_d1 daily516/a` après replay H1-601, qui fournit les empreintes. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/flowsideecho_d1.py)
