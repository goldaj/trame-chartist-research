# H1-472 · SLOOSCLOCK21 : le bulletin tranche, le tableau était annoncé le 2 août

Les quatre bulletins 2021 déclarent une diffusion à **14 h ET**. La date imprimée correspond à chaque fois au tableau statistique. Pour juillet, le [bulletin](https://www.federalreserve.gov/data/documents/sloos-202107-fullreport.pdf) indique **le 2 août**, comme le [tableau](https://www.federalreserve.gov/data/sloos/sloos-202107-table-1.htm), alors que la [page de résumé](https://www.federalreserve.gov/data/sloos/sloos-202107.htm) affiche le **3 août** comme dernière mise à jour. La différence ne suffit pas à savoir ce qui a changé dans le résumé.

| Bulletin | Diffusion déclarée en UTC | Première heure pleine strictement postérieure |
|---|---:|---:|
| [1er février](https://www.federalreserve.gov/data/documents/sloos-202101-fullreport.pdf) | 19 h | 20 h |
| [3 mai](https://www.federalreserve.gov/data/documents/sloos-202104-fullreport.pdf) | 18 h | 19 h |
| [2 août](https://www.federalreserve.gov/data/documents/sloos-202107-fullreport.pdf) | 18 h | 19 h |
| [8 novembre](https://www.federalreserve.gov/data/documents/sloos-202110-fullreport.pdf) | 19 h | 20 h |

Sept bulletins distincts avec heure déclarée en incluant [les trois de 2020](../20261208_s3r_exotic_sloosclock/REPORT.md). La règle n’utilise ni l’heure du serveur ni une réception mesurée. Aucune jointure, aucun modèle ou score BTC.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_exotic/sloosclock21_h1_472.py), [empreintes et agrégats](metrics.json). Deux répliques identiques ; `python research/s3r_exotic/sloosclock21_h1_472.py` nécessite D1-387 et quatre PDF, `--fetch` relance les quatre GET bornés. Réserve fermée.
