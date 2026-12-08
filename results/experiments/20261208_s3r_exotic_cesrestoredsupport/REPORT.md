# H1-655 CESRESTOREDSUPPORT — deux années redeviennent comparables

Après vérification de onze premières éditions, le dernier chiffre CES disponible peut être joint aux publications JOLTS dans **deux années exploratoires, 2020 et 2021**, sans remplacer le dernier bulletin par un plus ancien lorsque sa valeur initiale manque.

| Contrôle calendaire | H+1 avant → après | J+1 avant → après |
|---|---:|---:|
| Calendrier seul | 1 440 → 1 440 h | 114 → 114 j |
| Dernier CES qualifié | 576 → 1 368 h | 42 → 114 j |
| Dernier CES et CES du même mois JOLTS | 360 → 1 296 h | 24 → 108 j |

Après correction, le dernier CES donne 19 éditions admissibles aux deux horizons (7 en 2020 et 12 en 2021). La comparaison plus stricte en donne 18 (6 et 12) ; hors cas d’embargo/phase TRAIN, JOLTS de mars 2020 est bloqué dans le cas latest et mars/avril dans le cas apparié. Le bulletin CES du 8 mai 2020 reste en quarantaine : il n’est ni antidaté ni remplacé par le précédent. Sa fenêtre écartée plafonne H+1, mais elle était déjà hors MONITOR pour J+1 dans le calendrier de départ. Le cap commun préspécifié est désormais franchi ; cela autorise un **pilote exploratoire apparié**, pas une preuve de performance, et 19 annonces ne sont pas 1 368 observations indépendantes. Les anciens pilotes JOLTS sans CES restent négatifs/inconclusifs.

[Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/cesrestoredsupport_h1.py). Les trois audits sources sont épinglés par blob et préfixe. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python research/token_grammar/cesrestoredsupport_h1.py`, deux sorties exactes. Aucun prix lu, pas de fit, réserve fermée.
