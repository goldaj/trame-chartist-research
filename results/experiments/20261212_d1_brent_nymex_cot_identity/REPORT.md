# J+1 : quatre éditions CFTC du Brent NYMEX identifiées et datées

[Protocole](PROTOCOL.md). Les quatre archives sectorielles contiennent le même code **06765T** : Brent Crude Oil Last Day, **NYMEX**, version désagrégée futures seuls, contrats de 1 000 barils. Ce n’est ni le Brent ICE, ni le WTI ICE, ni le spread WTI–Brent.

| Date observée | Date en pied d’édition | Premier minuit UTC prudent | Net gérants / OI | Brut moyen directionnel / OI |
|---|---|---|---:|---:|
| [15 juin 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/petroleum_lf061521.htm) | 21 juin | 22 juin | −13,21 % | 6,61 % |
| [7 déc. 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/petroleum_lf120721.htm) | 10 déc. | 11 déc. | −5,45 % | 7,22 % |
| [14 déc. 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/petroleum_lf121421.htm) | 17 déc. | 18 déc. | −5,98 % | 6,95 % |
| [21 déc. 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/petroleum_lf122121.htm) | 27 déc. | 28 déc. | −6,80 % | 6,43 % |

Recalcul : dans chaque bloc `Code-06765T`, prendre la première ligne `All` (Positions, pas la ligne des pourcentages arrondis). Le net est `100*(L−S)/OI`, le brut moyen directionnel `50*(L+S)/OI`, avec L et S sous Managed Money, hors Spreading. Le signe reste négatif, mais les niveaux ne sont pas constants. En décembre, le net passe de −5,45 % à −6,80 %, tandis que le brut moyen directionnel baisse également (7,22 % → 6,43 %) : aucun de ces ratios ne permet à lui seul d'inférer le volume négocié.

La règle vendredi aurait ouvert **trois jours trop tôt** à J+1 dans chacun des deux cas du 15 juin et du 21 décembre. La [note CFTC sur Juneteenth](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) corrobore le premier décalage. Le pied `Updated` n’établit pas l’heure exacte de première diffusion ; garder l’activation prudente et examiner les révisions pour un lot étendu. Ces quatre dates ne suffisent pas à apprendre un score. Aucun accès aux cibles, à la réserve ou au compte Hyperliquid.
