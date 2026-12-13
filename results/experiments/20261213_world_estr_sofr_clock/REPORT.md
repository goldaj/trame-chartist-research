# WORLD : €STR et SOFR n’arrivent pas au même moment

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions de fuseaux passées. La [BCE](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.fr.html) établit le lancement : première publication le **2 octobre 2019**, transactions du 1er ; [présentation BCE de 2019](https://www.ecb.europa.eu/stats/euro-short-term-rates/interest_rate_benchmarks/WG_euro_risk-free_rates/shared/pdf/20191204/2019_12_04_WG_on_euro_RFR_meeting_Item_5_Presentation_Subgroup_7.pdf#page=7), fixing initial −0,549 %. Le [pré-€STR](https://www.ecb.europa.eu/pub/pdf/ecbu/eb202003.en.pdf#page=88) est une série informative distincte, pas un historique utilisable comme benchmark avant son lancement. €STR est un financement en euros non garanti ; [SOFR](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) concerne le repo garanti par des Treasuries en dollars. Leur différence brute n’est ni un taux réel ni un rendement en devises comparable.

Nominalement, [08 h pour €STR et correction éventuelle à 09 h](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/eurostr_qa.fr.html) ; environ [08 h New York pour SOFR, correction éventuelle vers 14 h 30](https://www.newyorkfed.org/medialibrary/Microsites/arrc/files/2019/Users_Guide_to_SOFR.pdf#page=10). En interprétant les horaires en temps locaux, voici le scénario UTC (pas de mesures individuelles de publication) :

| Jour de publication | €STR nominal / fin de correction | SOFR nominal / fin de correction | Écart nominal |
|---|---:|---:|---:|
| 2 oct. 2019 | 06 h / 07 h | 12 h / 18 h 30 | 6 h |
| 28 oct. 2019 | 07 h / 08 h | 12 h / 18 h 30 | 5 h |
| 4 nov. 2019 | 07 h / 08 h | 13 h / 19 h 30 | 6 h |
| 15 mars 2021 | 07 h / 08 h | 12 h / 18 h 30 | 5 h |
| 29 mars 2021 | 06 h / 07 h | 12 h / 18 h 30 | 6 h |

Décalages fixes CET/EST donneraient artificiellement 07 h / 13 h UTC chaque jour. Les deux taux décrivent l’activité du dernier **jour de marché propre à la source**, pas toujours la veille calendaire ni la même séance entre zones. Pour un token commun : garder les deux âges, pas de nouveau bloc simultané avant les deux publications ; séparer version initiale et révisée et vérifier jours fériés d’origine. Pour comparer le stress de financement, tester plutôt les variations en points de base ou les écarts à une référence propre à chaque devise, pas le niveau brut présenté comme observable dès le jour d’opération. Aucune valeur BTC, aucun modèle.
