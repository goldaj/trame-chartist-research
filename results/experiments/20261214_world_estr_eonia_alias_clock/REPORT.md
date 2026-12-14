# €STR et EONIA : deux horaires, un seul signal après la bascule de 2019

[Protocole](PROTOCOL.md) · [Calcul](check.js) · [Grille locale](clock.json)

La [publication d’époque de la BCE](https://www.ecb.europa.eu/press/economic-bulletin/focus/2019/html/ecb.ebbox201907_01~b4d59ec4ee.fr.html) sépare le jour de transaction du jour de diffusion. Les [minutes du groupe de travail d’octobre 2019](https://www.ecb.europa.eu/stats/euro-short-term-rates/interest_rate_benchmarks/WG_euro_risk-free_rates/shared/pdf/20191016/2019_10_16_WG_on_euro_RFR_meeting_Minutes.pdf) confirment les deux premiers horaires de la bascule. Le [rapport opérationnel](https://www.ecb.europa.eu/pub/pdf/other/ecb.wgeurorfr_impacttransitioneoniaeurostrcashderivativesproducts~d917dffb84.en.pdf) documente le changement de formule et le passage du même jour au lendemain ouvré.

| Série | Observation | Publication | Première heure locale entière simulée |
|---|---|---|---|
| Ancien EONIA | 30 septembre 2019 | 30 septembre, ancien horaire 19 h | 19 h |
| €STR initial | 1er octobre 2019 | 2 octobre à 8 h | 8 h |
| EONIA recalibré | 1er octobre 2019 | 2 octobre à 9 h 15 | 10 h |

Aucune publication des deux séries le 1er octobre ([historique BCE](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/eurostr_overview.fr.html)). Une jointure de l’EONIA recalibré sur l’ancienne règle « 19 h le jour de l’observation » l’anticiperait de 14 h 15 au démarrage. À observation commune, le premier €STR précède EONIA de 75 minutes. Après la bascule, `EONIA = €STR + 8,5 pb` : leurs variations et leur rang temporel sont identiques à calendrier et millésime alignés. Leur donner deux voix créerait un double compte, pas une deuxième mesure macro.

La [décision BCE de juillet 2019](https://www.ecb.europa.eu/press/govcdec/otherdec/2019/html/ecb.gc190726~fff4976dfc.en.html) prévoit une éventuelle republication de l’€STR à 9 h si l’erreur dépasse 2 pb. Ne pas traiter la série finale comme la première publication lorsque le type de publication n’est pas contrôlé. Les heures de ce dossier sont locales, pas des reçus UTC : intégrer le fuseau et les jours TARGET2 avant H+1. Une variation standard et un événement de révision doivent rester distincts. Pas d’estimation, de BTC ni de réserve.
