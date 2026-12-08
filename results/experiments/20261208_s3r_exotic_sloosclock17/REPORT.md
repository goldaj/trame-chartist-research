# H1-477 SLOOSCLOCK17 — quatre horodatages Fed
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_exotic/sloosclock17_h1_477.py) · [Agrégat](metrics.json)

| PDF officiel | Date sur le PDF | Heure UTC déclarée | Borne horaire UTC |
|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/boarddocs/snloansurvey/201702/fullreport.pdf) | 6 fév. 2017 | 19 h | 20 h |
| [Avril](https://www.federalreserve.gov/data/sloos/201705/fullreport.pdf) | 8 mai 2017 | 18 h | 19 h |
| [Juillet](https://www.federalreserve.gov/data/sloos/201708/fullreport.pdf) | 31 juil. 2017 | 18 h | 19 h |
| [Octobre](https://www.federalreserve.gov/data/sloos/201710/fullreport.pdf) | 6 nov. 2017 | 19 h | 20 h |

Les quatre heures déclarées sont 14 h ET et les dates concordent avec les résumés et tableaux HTML. Pour juillet, le PDF confirme que le chemin `201708` ne représente pas le mois de publication. Dix-neuf éditions sur 2017–21 ayant une heure déclarée sont maintenant documentées, sans supposer la première disponibilité réseau ni compter les heures répétant une même observation macro comme des événements indépendants. Aucun ajustement ni jointure BTC, réserve fermée.

Rejouer `python research/s3r_exotic/sloosclock17_h1_477.py --fetch`, puis sans `--fetch` après D1-392. Deux lectures des mêmes captures identiques ; SHA-256 `b672607d1a91fde8fc814b3a7eb90d5fe3f2686d2c41f465ba9d3a637dbe8bdb`.
