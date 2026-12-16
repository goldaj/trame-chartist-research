# H+1 · Le changement d’échelle améliore un peu les probabilités, pas le token exact

| Traitement de l’accélération de l’amplitude | Tokens exacts 2020 (8 688 h) | 2021 (8 760 h) |
|---|---:|---:|
| Un seul ratio, sans état d’accélération | 1 781 | 1 683 |
| État courant, histogrammes mis à jour | 1 793 | 1 664 |
| État courant, histogrammes TRAIN figés | 1 774 | 1 674 |
| État retardé d’un jour, même échelle d’émission | 1 781 | 1 670 |

L’accélération actuelle change **1 194 et 906** quartiles émis contre le ratio simple et apporte **+12 puis −19** tokens justes ; les deux intervalles par mois croisent zéro. La log-perte d’amplitude baisse un peu (1,30458→1,30224 et 1,32767→1,32411) et le Brier ordonné aussi, de **0,21 % et 0,44 %** environ. Le changement retardé d’un jour n’a pas autant d’effet ; la variante figée actuelle garde quasiment tout le gain de probabilités. Ni le classement exact ni le bénéfice du réapprentissage n’est reproduit.

Même quartile absolu pour chaque bras, support des 72 heures antérieures vérifié, aucun usage des amplitudes futures ; mutation des amplitudes postérieures sans effet avant clôture. Direction CUT constante et réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_h1_token_amplitude_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
