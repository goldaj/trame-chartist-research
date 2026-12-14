# BTC–PAXG : 40 confirmations robustes aux ordres de tous les groupes

Sur les 8 734 heures déjà contrôlées, une émission est **possible** 1 950 fois, **certaine** 60 fois (toutes avec sens et heure certains), et il y a **40 certificats** à trois heures distinctes dans tous les mondes compatibles. Les 40 sont également dans le masque strict initial de 328 cas. Pour 268 des 328, un autre état hérité d’un ordre antérieur compatible peut empêcher toute émission à cette heure.

Les deux conventions fixes produisent le même signe à 255 dates, mais dans 195 cas l’accord ne tient pas sous un ordre mixte. Les confirmations du chemin où l’on n’ordonne pas les doubles mises à jour ne sont pas automatiquement des confirmations robustes de tous les chemins possibles. Les deux approches répondent à deux questions différentes.

Cet écart à ±10 pb vient de l’information manquante sur les ordres dans le bar, pas d’un calcul de performance. Sans véritables horodatages natifs de réception, la variante n’a pas un support suffisant pour un modèle H+1. Pas d’étiquette, pas d’ajustement.

Rejeu : garder côte à côte le [lecteur BTC](../20261214_h1_reentry_content_at_equal_mask/h1_reentry_content_at_equal_mask.py), le [lecteur des événements](../20261214_h1_btc_paxg_handshake_admission/h1_btc_paxg_handshake_admission.py) et l’[automate à ordre partiel](../20261214_gram_handshake_partial_clock/gram_handshake_partial_clock.py). Le lecteur d’événements est appelé sans étiquettes. [Protocole](PROTOCOL.md) · [Code](valid_btc_paxg_partial_clock.py) · [Mesures](metrics.json).