# WORLD — Futures seuls et positions options comprises ne sont pas la même mesure
Sur l’épisode argent COMEX 084691 déjà [indexé en futures seuls](../20261216_world_silver_cot_vintage_pilot/REPORT.md), la [CFTC, édition combinée du 2 février 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/options/other_lof020221.htm), donne les positions et la variation depuis le 26 janvier. Les trois champs compatibles reconstruits de janvier (intérêt ouvert, longs et shorts non déclarants) concordent avec la [publication combinée legacy du 26 janvier](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/options/deacmxlof012621.htm). Les gestionnaires de janvier sont reconstruits par la différence désagrégée, pas vérifiés dans la publication legacy (catégories différentes).

| Mesure du 26 janvier au 2 février | Futures seuls | Futures et options |
|---|---:|---:|
| Variation de l’intérêt ouvert | +7,09 % | +13,07 % |
| Net gestionnaires / intérêt ouvert | 25,61 → 21,49 % | 23,24 → 18,83 % |
| Net non déclarants / intérêt ouvert | 11,29 → 12,48 % | 10,40 → 10,93 % |

Le sens est concordant sur ce seul épisode, pas l’amplitude. Les [notes officielles](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm) précisent que les options sont converties en équivalents futures pondérés par delta. Un mouvement d’intérêt ouvert combiné n’est donc pas un nombre brut de contrats nouveaux, et le soustraire au futures seul ne donne pas une mesure d’achats physiques. Choisir le type explicitement avant tout test, garder horloges et millésimes séparés. [Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json). Aucun backtest.
