# H1-564 SWINGGAPS

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/swinggaps_h1.py). Quatre accents tirés des huit dernières amplitudes. L'ordre des trois espacements donne un contraste de rythme ; le témoin tourne ces écarts à durée totale, minimum, médiane, maximum et ancrages identiques. La sélection des accents est faite sur l’ensemble de la fenêtre déjà close, pas au fil de ses heures ; une modification postérieure laisse le token inchangé.

43 800 origines, 43 056 ajustées. Contraste positif sur 21 035, négatif sur 13 960. Rotation : 36 961 tokens et 349 décisions distincts. Marges seules : 401 décisions distinctes.

Précision équilibrée **55,540 %**, rotation 55,666 %, marges 55,691 %, CUT 55,714 %. Écart CUT −0,175 point, IC95 % par mois [−0,327 ; −0,033]. Le Brier est nominalement meilleur que CUT (0,245593 contre 0,245642), mais le témoin tourné est meilleur encore (0,245584). Le rythme n'apporte donc pas de gain directionnel ; ne pas sélectionner une autre rotation rétroactivement.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.swinggaps_h1 exotic564/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
