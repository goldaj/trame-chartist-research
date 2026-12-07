# D1-187 FOOTCLOCK18 — contrôles CFTC du millésime de situation 2018

[Protocole](../../../research/s3r_d1/PROTOCOL_187_FOOTCLOCK18.md) · [Code](../../../research/s3r_d1/footclock18_d1_187.py) · [Manifestes et empreintes](metrics.json)

39 situations CME Bitcoin 133741 de l'archive TFF Futures Only épinglée, dont **38 appariées** aux pages originales par date, contrat, positions et pied de mise à jour. 34 ont un écart de trois jours ; les quatre exceptions qualifiées sont :

| Situation | Édition au pied de la page | Écart |
|---|---|---:|
| 2018-12-04 | [2018-12-10](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf120418.htm) | 6 j |
| 2018-12-18 | [2018-12-20](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf121818.htm) | 2 j |
| 2018-12-24 | [2019-02-01](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf122418.htm) | 39 j |
| 2018-12-31 | [2019-02-05](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf123118.htm) | 36 j |

La [page demandée au 25 septembre](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/financial_lf092518.htm) porte le 18 septembre, donc rejetée ; la série qualifiée a une rupture de 14 jours. Les [avis officiels de septembre](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) attestent une correction du rapport **Legacy** (pas des concentrations TFF) la semaine précédente, mais ne permettent pas d'attribuer le mauvais chemin à cette correction. Aucune mention corrective explicite détectée dans les 38 pages acceptées, ce qui ne prouve pas l'absence de révisions non indiquées. Pas d'entraînement ni d'usage des bougies BTC ; les éditions de février ne sont pas exploitables en 2018.

Cache d'environ 4,31 Mo pour ce lot, réutilisation des pages de D1-183, second passage sans réseau et métriques identiques. Prochaine étape : relier proprement les millésimes 2019–21 par lots, sans assimiler les dates de pied à la minute de première publication. Conserver les trous. Rejouer `python -m research.s3r_d1.footclock18_d1_187 --out daily187` depuis le cache épinglé (option `--fetch` seulement pour les pages non présentes).
