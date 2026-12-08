# D1-393 RANGEBALLOT — ordre des hauts et des bas
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/rangeballot_d1.py) · [Agrégats](metrics.json)

Les hauts et les bas votent en sens opposé dans 17,47 % des paires et 15,46 % des paires avec la dernière bougie. Le vote terminal net diffère du vote des clôtures dans 83,41 % des fenêtres ajustables. Les paires appartenant à une même fenêtre ne sont pas indépendantes.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs TWIN |
|---|---:|---:|---:|
| Vote des bornes | 52,377 % | 0,247770 | 212 |
| Vote des clôtures | 52,571 % | 0,247658 | 235 |
| Marges seules | 53,148 % | 0,247696 | 191 |
| TWIN | 54,521 % | 0,247736 | 0 |

1 826 jours, dont 1 706 ajustables. Écart vs TWIN −2,144 points, IC 95 % par mois [−3,626 ; −0,574] points. L'écart entre vote des bornes et vote des clôtures reste incertain, mais aucun gain ne se dégage dans ce test. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/rangeballot_d1.py daily393/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet ; SHA-256 agrégat `7fc13e5d6b9f6a37e8d04710fcc044a575256192732203075a3ff49374d49e08`, archive privée `0798118307e145b889497848163b7879150edb1da03e7d16d4903a741dbebea2`. Aucune prévision individuelle publiée.
