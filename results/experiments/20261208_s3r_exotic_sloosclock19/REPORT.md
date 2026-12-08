# H1-474 SLOOSCLOCK19 — le PDF d’avril contient déjà les chiffres
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_exotic/sloosclock19_h1_474.py) · [Agrégat](metrics.json)

Les quatre PDF affichent 14 h ET. Heures UTC déclarées puis heure entière suivante retenue par prudence :

| PDF Fed | Date | Déclarée UTC | Borne UTC |
|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/data/documents/sloos-201901-fullreport.pdf) | 4 fév. | 19 h | 20 h |
| [Avril](https://www.federalreserve.gov/data/documents/sloos-201904-fullreport.pdf) | 6 mai | 18 h | 19 h |
| [Juillet](https://www.federalreserve.gov/data/documents/sloos-201907-fullreport.pdf) | 5 août | 18 h | 19 h |
| [Octobre](https://www.federalreserve.gov/data/documents/sloos-201910-fullreport.pdf) | 4 nov. | 19 h | 20 h |

Le [tableau HTML d'avril](https://www.federalreserve.gov/data/sloos/sloos-201904-table-1.htm) affiche le 6 juin, alors que le PDF annonce le 6 mai. Les 12 cellules d'effectif vérifiées, incluant le total de chacune des deux classes C&I, sont identiques dans les deux documents. Pour ces valeurs précises, une future jointure peut donc citer le PDF daté et non la date d'actualisation du tableau. Cela ne mesure pas l'heure de la première arrivée réseau et ne prouve pas l'absence de réédition. Pas de jointure ni d'ajustement à ce stade. Onze PDF qualifiés avec les deux audits antérieurs, réserve 2022–26 fermée.

Rejouer `python research/s3r_exotic/sloosclock19_h1_474.py --fetch`, puis sans `--fetch` après D1-389. Deux lectures des mêmes captures identiques octet pour octet ; SHA-256 `6cfe3285a1fc9fb7dc3531a23a5529b215ba597caf3b8c68d2a8997dbe9d99df`.
