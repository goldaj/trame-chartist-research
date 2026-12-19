# WTI négatif : le log est indéfini et le pourcentage peut inverser le sens
[Protocole](PROTOCOL.md) · [Rapport CFTC, novembre 2020](https://www.cftc.gov/media/5296/InterimStaffReportNYMEX_WTICrudeOil/download) · [Avis CME du 15 avril 2020](https://www.cmegroup.com/notices/clearing/2020/04/Chadv20-160.html). Sur l’échéance WTI **mai 2020**, la clôture du 17 avril vaut 18,27 $/b, puis le règlement quotidien du 20 avril −37,63 $/b. Ne pas prendre 17,73 $/b, qui est **l’ouverture** du 20. Le [règlement à l’échéance du 21](https://www.cmegroup.com/education/articles-and-reports/why-cushing-matters-a-look-at-the-wti-benchmark) est 10,01 $/b. Ce n'est pas le Brent.

| Suite du même contrat | Écart signé $/b | Variation divisée par le prix précédent | Différence asinh à 20 $/b | Log strict |
|---|---:|---:|---:|---|
| 17 → 20 avril | −55,90 | -305.97 % | -2.2082 | absent |
| 20 → 21 avril | +47,64 | -126.60 % | +1.8710 | absent |

Face à un dénominateur négatif, le pourcentage indique une baisse alors que le montant monte. Le log n'est pas défini sur ces prix. Le calcul `asinh(P2 / 20) - asinh(P1 / 20)` est monotone et conserve le sens, sans être un rendement en pourcentage ; le témoin cents (prix et échelle multipliés par 100) est identique. Pour le 20 avril, l'écart de règlement mai–juin de −58,06 $/b implique juin **+20,43** à partir de ces deux chiffres publiés : un écart **entre contrats à même date**, pas le changement temporel du même contrat.

**Garde TRAME :** porter l’échéance et le type de valeur (règlement, ouverture, spot) dans le token ; signal « log non défini » plutôt que zéro ou prix absolu, écarts signés à échelle fixée sur TRAIN si étudiés, ruptures de roulement explicites. Le test ne tranche pas la performance de cette transformation et ne mélange pas d'historique 2022–26.
