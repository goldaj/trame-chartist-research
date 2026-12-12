# J+1 : lisser le point d'entrée ne fait pas mieux que TWIN

[Protocole](PROTOCOL.md) · [Code](check.py). **1 826 origines / 60 mois UTC**. Contrairement aux audits [ANCHORMARK](../20261206_s3r_d1_anchormark/REPORT.md) et [BINANCEMARK](../20261206_s3r_d1_binancemark/REPORT.md), la cible n'est **jamais** lissée : seule la représentation de l'entrée change. La vraie marque courante diffère de la médiane des trois heures sur 1 327 jours. Préfixes et vrai minuit UTC vérifiés, TWIN reproduit.

| Bras | BA | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN original | 54,521 % | 0,247736 | — |
| R · marque des entrées lissée | 52,842 % | 0,248215 | 87 / 118 |
| G · R + écart clôture/médiane à t | 53,504 % | 0,247933 | 86 / 104 |
| D · R + le même écart à t−1 jour | 53,351 % | 0,248321 | 97 / 118 |

Différences de BA par blocs mensuels : R−TWIN **−1,678 pt [−3,453 ; +0,020]**, G−R **+0,661 [−0,418 ; +1,806]**, G−D **+0,153 [−1,194 ; +1,487]**, G−TWIN **−1,017 [−2,582 ; +0,535]**. La marque brute dans l'entrée mérite d'être conservée ; le résultat n'établit ni qu'elle est tout le signal, ni que séparer son écart à la médiane apporte un gain stable. Le lissage modifie plusieurs descripteurs du chemin via le même point ; il ne constitue pas un modèle de spread ou un test d’exécution.

Rejeu : [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) renommé `twin_input.py`, même cache BTC épinglé, `PYTHONPATH` vers la racine et ce lecteur, un fil CPU, `python check.py`. Pas d'ordre, pas d'accès à la réserve et aucun résultat par origine publié.