# H1-537 EBPCOVERAGE

L'[index CDX, ancien chemin](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fwww.federalreserve.gov%2Feconresdata%2Fnotes%2Ffeds-notes%2F2016%2Ffiles%2Febp_csv.csv&from=2017&to=2021&output=json&fl=timestamp%2Cstatuscode%2Cdigest&filter=statuscode%3A200) répond avec 22 lignes HTTP 200, dont **12 captures distinctes** et 12 empreintes distinctes, sur **11 mois sur 60** (18,3 %). Le chemin courant donne une réponse vide pour 2017–21. Les points 2018 et 2020 de [D1-451](../20261208_s3r_d1_ebparchive/REPORT.md) sont retrouvés par leur timestamp. Les dix autres ne sont pas encore validés en contenu.

| Année | Captures UTC |
|---|---|
| 2017 | 1 et 21 janvier, 16 février, 11 mai |
| 2018 | 22 juillet |
| 2019 | 25 janvier, 21 juillet |
| 2020 | 16 mai, 19 août, 18 octobre |
| 2021 | 30 mars, 29 juillet |

Le plus long intervalle entre captures est de 436,87 jours, entre mai 2017 et juillet 2018. Une capture H1 ne donne ni la date de première diffusion ni des observations indépendantes à chaque heure. Les heures de capture ne doivent pas être portées en arrière ; conserver les trous. Cette route n'offre pas une série mensuelle crédible sur toute la période, même si les dix pièces supplémentaires sont lisibles. Ces limites ne prouvent pas qu'aucune autre archive autorisée n'existe.

[Protocole avant sondage](PROTOCOL.md) · [Code d'inventaire](audit.py). Aucun CSV de valeurs ouvert pour ce cycle, aucun entraînement, aucune réserve ou ordre.
