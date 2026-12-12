# 261 adjudications de bons à 26 semaines, toutes réconciliées

[Protocole](PROTOCOL.md) · [Code](check.py) · `python check.py <cache-privé>`. [Fiscal Data / auctions_query](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/treasury-securities-auctions-data). Trois réponses complètes, dates de janvier 2017 au 29 décembre 2021, 261 lignes et 261 journées distinctes. Les montants soumis/acceptés des trois classes réconcilient le total compétitif partout. Toutes les lignes portent un nom de PDF correspondant à la date d'enchère ; ce contrôle de nom ne prouve pas l'heure de diffusion ni que chaque PDF a été lu.

| Bloc | Lignes | SHA-256 |
|---|---:|---|
| 2017–19 | 157 | `de3efef2369906a2442e34ec43ea831e045fc4c10f19afef8a9a0e25acb92beb` |
| 2020 | 52 | `f74711326c516ee07d1c67b7872dbb6540c7d0b39a4250283ebd6499d7561ff1` |
| 2021 | 52 | `74236df49c32b89ab5ed668e0e1640e683a59732f4b63961f0d9766c737e177b` |

Le taux d'acceptation absolu des indirects et leur part des montants compétitifs servis évoluent en sens opposés **166/260 fois (63,85 %)** ; aucun égalité exacte consécutive pour la part servie. La [grammaire de compensation exacte](../20261212_gram_treasury_composition_compensation/REPORT.md) ne peut donc pas s'activer sur cette archive. Les deux variables continues, elles, ne se remplacent pas. Il y a 65 réouvertures, à distinguer d'une nouvelle émission ; cinq clôtures à 10 h ET plutôt qu'à 11 h 30 ET. `record_date` est égal à la date d'émission dans 261/261 cas. La garde de disponibilité reste fondée sur le jour des annonces originales corroborées avec marge, pas sur ces métadonnées. Pas de score BTC, aucune réserve lue.
