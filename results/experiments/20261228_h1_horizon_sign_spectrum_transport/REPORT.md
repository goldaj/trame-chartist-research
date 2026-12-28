# Transport horaire du spectre rétrospectif des signes

8 fits, 16 évaluations, 8 750 TRAIN 2018, deux DEV 1 454 heures. Seize archives BTC/USD Bitstamp vérifiées, 256 fixtures, deux replays identiques octet pour octet, SHA-256 métriques `150f9e315174c370bb8f4e42689127fb586cc8ff17f230872a82a349745dc97e`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Bras | BA août-sept. | BA nov.-déc. | flips vs LAST | borne vs LAST (points) |
|---|---:|---:|---:|---:|
| LAST | 54,871 | 57,089 | 0/0 | 0,000/0,000 |
| BAG | 54,867 | 56,950 | 2/2 | -0,143/-0,283 |
| RANK | 55,169 | 57,587 | 134/139 | -0,983/-0,651 |
| TURN | 55,009 | 57,504 | 95/107 | -0,832/-0,894 |
| RUN | 54,090 | 57,099 | 210/222 | -2,319/-1,393 |
| JOINT | 55,935 | 57,745 | 242/263 | -0,607/-1,395 |
| ROT | 54,955 | 57,923 | 319/317 | -1,954/-1,175 |
| LAG | 54,238 | 55,905 | 65/90 | -1,490/-1,969 |

JOINT fait nominalement mieux que LAST sur les deux fenêtres (55,935 vs54,871 %, puis57,745 vs57,089 %), 128 réparations/114 dégradations puis136/127 (14 et 9 prévisions justes supplémentaires). Les bornes appariées restent négatives : −0,607 et −1,395 point ; aucune borne positive simultanément contre BAG, RANK, ROT, LAG. La rotation est meilleure au second lot (57,923 %). Les mots JOINT changent par rapport à ROT sur 786 puis 799 origines, mais cela ne démontre pas la valeur de l'ordre. NLL JOINT pire dans la première fenêtre (0,695823 vs0,688749), meilleure dans la seconde (0,679155 vs0,683221), et rotation encore meilleure dans la seconde. RANK améliore aussi nominalement les deux, sans borne positive contre LAST.

Limites : paramètres transférés sans retouche depuis J1, les deux fenêtres H1 sont déjà utilisées, CUT non apparié, pas de première réception attestée. Un gain nominal sur deux sous-lots ne valide ni le mécanisme ni 60 %. Ne pas réoptimiser, aucune promotion. Aucun prix brut, poids, prévision individuelle publié. Réserve fermée.
