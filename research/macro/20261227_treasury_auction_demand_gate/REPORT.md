# Adjudications nominales et réelles à dix ans : nouvelle information macro indépendante

## Question et sources

Au-delà du niveau des taux réels, la demande effectivement exprimée à l'enchère (ratio demandes/offres acceptées, part des concessionnaires, écart rendement marginal/médian) peut révéler des changements de demande distincts d'un mouvement de prix BTC. Ne pas confondre l'écart marginal/médian avec la surprise face au rendement when-issued : ce dernier n'est pas fourni. Les adjudications de TIPS et de notes nominales ne sont pas simultanées ; ne pas soustraire leur rendement sans contrôler leur âge et la maturité restante.

- [Fiscal Data Treasury Securities Auctions](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/) : API historique et champs de demande ; [politique de données ouvertes](https://fiscaldata.treasury.gov/about-us/#licensing), réutilisation commerciale/non commerciale explicitement autorisée par le Bureau of the Fiscal Service.
- [Archives de résultats](https://www.treasurydirect.gov/auctions/auction-previous-announcements-results/) : communiqués historiques TIPS depuis 1997, autres titres depuis juillet 1998. [Description du processus](https://www.treasurydirect.gov/research-center/history-of-marketable-securities/auctions/auctions-indepth/) : heure habituelle de clôture compétitive 13 h Eastern, pas heure attestée de diffusion de chaque résultat.

## Qualification effectuée

Échantillon API janvier 2018 accessible depuis le cloud, HTTP 200 après refus de lecture du Web Search. Requête bornée au 01/01/2012–31/12/2021, original_security_term=10-Year, 182 résultats pour total déclaré 182, tous uniques par CUSIP/date. 122 notes nominales, 60 indexées inflation. Plage réelle 11/01/2012–08/12/2021. Champs retenus complets ; SHA-256 `c89912dee8595dc65b5294d2e19731ff369289e8370d1d21014a2a6b1c8a1d8d`, 126301 octets. Pas de données 2022–2026 demandées. Heures de clôture compétitive 177×13h, 4×11h30, 1×11h. **record_date=issue_date pour 182/182** (2 à 14 jours après l'enchère), ce n'est pas l'heure de réception. L'annonce précède généralement de 6–7 jours ; une même date ne prouve pas une heure disponible.

Témoin documentaire sélectionné selon une règle fixe pour chaque catégorie : premier, premier en 2019, dernier communiqué. Le XML premier a retourné 404 sur le chemin historique testé ; PDF 6/6 accessibles HTTP 200. Date imprimée et trois champs (rendement marginal, rendement médian, bid-to-cover) comparés exactement en Decimal aux résultats API, 18/18 concordent. Les PDF sont datés de l'adjudication, alors que record_date se situe plusieurs jours après. Aucun horodatage de première réception vérifié ; les éditions actuellement archivées ne constituent pas une preuve d'absence de correction.

| Catégorie | Date | PDF | Concordance | Décalage record_date (jours) |
|---|---|---|---:|---:|
| Nominal | 2012-01-11 | [R_20120111_1.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2012/R_20120111_1.pdf) | 3/3 | 6 |
| Nominal | 2019-01-09 | [R_20190109_1.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190109_1.pdf) | 3/3 | 6 |
| Nominal | 2021-12-08 | [R_20211208_2.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211208_2.pdf) | 3/3 | 7 |
| TIPS | 2012-01-19 | [R_20120119_1.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2012/R_20120119_1.pdf) | 3/3 | 12 |
| TIPS | 2019-01-17 | [R_20190117_3.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190117_3.pdf) | 3/3 | 14 |
| TIPS | 2021-11-18 | [R_20211118_3.pdf](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211118_3.pdf) | 3/3 | 12 |

## Limites et suite

- Source ouverte effectivement obtenue, distincte du prix et des taux interpolés. Les 176 autres communiqués restent à contrôler si l'on veut utiliser l'heure d'enchère plutôt qu'un témoin à disponibilité retardée. Les 6 témoins ne suffisent pas à établir une série point-in-time complète. Ne pas promettre un signal H+1 avant cette qualification.
- Test exploratoire futur préenregistré à date d'émission+un jour UTC (témoin conservateur, disponibilité exacte non prouvée) : comparer présence/âge/calendrier de l'événement (et retard), puis direction du ratio de couverture, part du concessionnaire dans les acceptations compétitives et dispersion marginal/médian, par type séparé. Seuils TRAIN-only, support commun, mêmes cibles BTC, sans remplissage par information ultérieure. Sur échantillon pareil, ne pas confondre mémoire d'une observation mensuelle répétée sur 30 jours avec 30 observations indépendantes. Test au niveau événement et contrôles calendrier priorisés. Réserve fermée ; aucun fit, aucun score ajouté.

[Métriques de qualification](METRICS.json) · [Requête et contrôle](qualify.py). Aucune position/ordre ni information individuelle.