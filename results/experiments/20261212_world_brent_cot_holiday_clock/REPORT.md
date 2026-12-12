# WORLD : le Brent ICE des positions hebdomadaires n’est pas le Brent NYMEX

**Qualification des sources et des dates, pas un backtest.** ICE Futures Europe publie des positions agrégées par catégorie, pas un cours de pétrole ni le contrat Hyperliquid. Séparer « futures seuls » et « futures + options », ainsi que le rapport financier de la série réglementaire MiFID II. Voir les [notes méthodologiques ICE](https://www.ice.com/publicdocs/futures/CoT_Notes.pdf), datées de 2025 : elles décrivent un vendredi à 18 h 30 Londres en régime ordinaire actuel, pas une preuve de l’horaire de chaque édition ancienne.

| Photo des positions | Publication prévue UTC | Source contemporaine |
|---|---|---|
| 24 déc. 2018 (lundi) | 28 déc. 2018, 18 h 30 | [ICE 18/227](https://www.ice.com/publicdocs/circulars/18227.pdf) |
| 31 déc. 2018 (lundi) | 4 janv. 2019, 18 h 30 | ICE 18/227 |
| 22 déc. 2020 | 28 déc. 2020, midi | [ICE 20/189](https://www.ice.com/publicdocs/circulars/20189%20.pdf) |
| 29 déc. 2020 | 4 janv. 2021, midi | ICE 20/189 |
| 21 déc. 2021 | 27 déc. 2021, midi | [ICE 21/221](https://www.ice.com/publicdocs/circulars/21221.pdf) |
| 28 déc. 2021 | 3 janv. 2022, midi | ICE 21/221 ; valeurs exclues, publication après coupure |

Le raccourci « vendredi 18 h 30 Londres » avance de **65 h 30** chacune des trois publications de lundi à midi admissibles. Pas de valeur autorisée à une origine antérieure à l'heure publiée, et une heure programmée n’est pas la preuve du délai de livraison. Les fichiers annuels repérés dans l’[index ICE](https://www.ice.com/cot-report-links) n’ont pas été récupérés ; ne publier aucune ligne et ne pas automatiser l’ingestion avant qualification des conditions d’usage du [Report Center](https://www.ice.com/publicdocs/data/ICE_Report_Center_Click_Through_Agreement.pdf). Aucun clic d’acceptation effectué.

Alternative publiquement référencée : [CFTC, pétrole futures seuls, 14 décembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/petroleum_lf121421.htm), code **06765T**, Brent Crude Oil Last Day **NYMEX**. Candidat distinct, non substitut à ICE Brent dans un même historique. Vérifier son propre calendrier CFTC avant essai. Pour un futur protocole à données autorisées, préférer net des positions par intérêt ouvert, variation intra-source et témoin simplement retardé. Ne jamais coller rétroactivement les deux venues. Aucune réserve ni étiquette lue, aucun actif ou compte modifié.
