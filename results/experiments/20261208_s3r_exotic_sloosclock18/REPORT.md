# H1-476 SLOOSCLOCK18 — le PDF remet avril 2018 à sa place
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_exotic/sloosclock18_h1_476.py) · [Agrégat](metrics.json)

| PDF officiel | Date sur le PDF | Heure UTC déclarée | Borne horaire UTC |
|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/data/documents/sloos-201801-fullreport.pdf) | 5 fév. 2018 | 19 h | 20 h |
| [Avril](https://www.federalreserve.gov/data/documents/sloos-201804-fullreport.pdf) | 8 mai 2018 | 18 h | 19 h |
| [Juillet](https://www.federalreserve.gov/data/documents/sloos-201807-fullreport.pdf) | 6 août 2018 | 18 h | 19 h |
| [Octobre](https://www.federalreserve.gov/data/documents/sloos-201810-fullreport.pdf) | 13 nov. 2018 | 19 h | 20 h |

Le [résumé](https://www.federalreserve.gov/data/sloos/sloos-201804.htm) et le [tableau HTML d'avril](https://www.federalreserve.gov/data/sloos/sloos-201804-table1.htm) affichent le 6 juin 2019, 394 jours après la date indiquée sur le PDF. Les 12 cellules d'effectif des deux classes C&I concordent exactement. Pour ces deux séries, conserver la provenance PDF, pas la date de mise à jour des pages. L'heure déclarée ne mesure pas la première livraison réseau. Quinze bulletins ont désormais une heure déclarée vérifiée en recoupant H1-471/472/474/476. Aucun ajustement ni jointure BTC, réserve fermée.

Rejouer `python research/s3r_exotic/sloosclock18_h1_476.py --fetch`, puis sans `--fetch` après D1-391. Deux lectures des mêmes captures identiques ; SHA-256 `c5a8e37dc0b7fd8adb7eac770f08855a1c575dd82a3508f36ec6b0b634fa121a`.
