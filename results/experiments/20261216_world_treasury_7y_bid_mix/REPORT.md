# WORLD · Le ratio d’adjudication à sept ans cache un déplacement des acheteurs

Trois PDF de résultats originaux vérifiés, même maturité et nouvelles émissions de taille proche. Les parts ci-dessous divisent les montants acceptés par le total des **offres compétitives acceptées**, pas par l’ensemble incluant les offres non compétitives.

| Adjudication | Offres / montant accepté | Part dealers | Part indirecte | Écart rendement marginal–médian |
|---|---:|---:|---:|---:|
| [28 janvier 2021](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210128_3.pdf) | 2,30 | 19,62 % | 64,10 % | 5,1 pb |
| [25 février 2021](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210225_3.pdf) | 2,04 | 39,81 % | 38,06 % | 9,6 pb |
| [25 mars 2021](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210325_3.pdf) | 2,23 | 24,73 % | 57,27 % | 7,5 pb |

En février, les offres compétitives totales baissent de 16,13 Md USD. Les indirectes baissent de 22,80 Md, partiellement compensées par les dealers (+3,57 Md) et les directes (+3,10 Md). Cette décomposition est distincte du simple ratio. Un « indirect » n’est pas nécessairement un acheteur étranger. L’écart marginal–médian est **interne aux offres acceptées** : faute du taux négocié juste avant l’adjudication, ce n’est pas une mesure de surprise par rapport au marché.

Les PDF portent des métadonnées de fabrication vers **13 h 02 à New York** les trois jours, après conversion du changement d’heure de mars. Il ne s’agit pas d’un journal de première publication ni de réception ; ne pas avancer une jointure H+1 avec cette seule preuve. Garder les [catégories officielles](https://www.treasurydirect.gov/research-center/timeline/auctions/) et vérifier davantage d’adjudications comparables avant un test. Aucun score calculé, réserve fermée.

SHA-256 dans l’ordre du tableau : `a6e171f970c80d2397cc9b67b9198ca88dae186b72d5f58aaf4f66a39e67ecc3`, `f6971290ebe767c7402d42728ed572b4fb0e9bd80ab0820b4a936f5c3114bdff`, `9bcf3d235737a2c05d91eba4e8fea1add413b6a2f8859715589032506e1ad4f3`. Lire les résultats avec `pdftotext -layout`; les métadonnées horaires avec `TZ=America/New_York pdfinfo fichier.pdf`.
