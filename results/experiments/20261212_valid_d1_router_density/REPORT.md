# J+1 : un routeur qui intervient rarement doit presque toujours avoir raison

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu **1 826 jours pré-2022**, TWIN **54,521 %**, 843 jours de classe non-hausse (350 erreurs TWIN) et 983 hausse (486 erreurs). Sans apprendre ni choisir les journées, calcul du minimum de corrections nécessaires selon la répartition des corrections et des dommages entre les deux classes. Comparaison exacte par fractions, vérifiée par énumération d'une mini-cohorte.

| Retournements | Part des jours | Cas de classes le plus favorable | Nombre utile suffisant pour toute répartition admissible |
|---:|---:|---:|---:|
| 38 | 2,08 % | Impossible même parfait (plafond 56,774 %) | Impossible |
| 100 | 5,48 % | 96/100 | Impossible : même 100 utiles peuvent tomber dans la classe majoritaire |
| 183 | 10,02 % | 135/183 (73,77 %) | 149/183 (81,42 %) |
| 365 | 19,99 % | 219/365 (60,00 %) | 247/365 (67,67 %) |
| 595 | 32,58 % | 325/595 (54,62 %) | 371/595 (62,35 %) |

L'intervalle de l'[oracle du pool](../20261211_valid_frozen_pool_bottleneck/REPORT.md) ne permet pas de simplement inverser les 595 désaccords : ce pool comprend seulement **264** cas que l'inversion répare. Même en lui attribuant les classes les plus favorables, inverser tout ce contingent plafonnerait à **53,343 %**, sous TWIN. Cela n'exclut pas un sous-ensemble : par exemple, à 183 interventions, il faudrait 135 à 149 corrections selon les classes, à localiser **avant** de connaître le label. Un routeur doit donc annoncer à la fois couverture et précision parmi ses changements ; aucun de ces nombres n'est un résultat prévisionnel.

Copier le [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) en `twin_input.py`, faire pointer PYTHONPATH vers la racine et ce lecteur, lancer `python check.py` en CPU un fil depuis le cache BTC épinglé. Aucune réserve ni publication par origine.