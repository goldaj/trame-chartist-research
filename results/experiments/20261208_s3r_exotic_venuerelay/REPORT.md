# H1-565 VENUERELAY

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/venuerelay_h1.py). Le token encode l'alternance de la place à l'amplitude **relative** la plus forte. L’échelle de chaque place utilise ses huit heures antérieures au sous-bloc ; une rotation change les appariements sans déplacer les marges. La fixture établit l’effet de l’ordre, et les vérifications écartent les trous et une mutation après la coupe. Non-conversion USD/USDT ; aucune interprétation en leadership, ni nouvel échantillon de dates indépendantes.

37 644 origines appariées, 36 611 ajustables. Rotation : 36 606 mots différents, mais seulement 363 décisions ; 349 décisions contre les marges. Sur support commun, précision équilibrée **56,152 %**, rotation 56,123 %, marges 56,134 %, CUT **56,143 %**. Sur toutes les 43 800 origines, **55,722 % contre 55,714 % CUT**, delta +0,008 point, IC95 % par mois [−0,117 ; +0,134]. Brier global 0,245611 contre 0,245642 ; écart descriptif. Aucun gain directionnel établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.venuerelay_h1 exotic565/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
