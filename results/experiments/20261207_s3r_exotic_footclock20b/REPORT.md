# H1-269 FOOTCLOCK20B — compléter les archives CFTC de 2020

[Protocole](../../../research/s3r_exotic/PROTOCOL_269_FOOTCLOCK20B.md) · [Code](../../../research/s3r_exotic/footclock20b_h1_269.py) · [Manifestes et empreintes](metrics.json)

**26/26** éditions TFF Futures Only du deuxième semestre de situation 2020 appariées au contrat CME Bitcoin 133741. 22 éditions avec un délai de trois jours ; les quatre autres :

| Situation | Date au pied de la page | Écart |
|---|---|---:|
| 2020-11-10 | [2020-11-16](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf111020.htm) | 6 j |
| 2020-11-24 | [2020-11-30](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf112420.htm) | 6 j |
| 2020-12-21 | [2020-12-28](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf122120.htm) | 7 j |
| 2020-12-29 | [2021-01-04](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf122920.htm) | 6 j |

Avec [D1-194](../20261207_s3r_d1_footclock20a/REPORT.md), la couverture de 2020 est 51/52. Couverture cumulée 2018–20 : **140/143**, trois trous connus. La date d'édition ne prouve pas l'heure de première publication ; aucune extrapolation si une archive manque. Le test ne lit ni cible BTC ni année réservée et n'entraîne aucun modèle. Reste à compléter 2021 avant d'évaluer un signal à délai conservateur, sur un protocole indépendant de qualification.

2,67 Mo en cache et replay exact sans réseau. Aucun HTML brut redistribué. Rejouer `python -m research.s3r_exotic.footclock20b_h1_269 --out exotic269` sur le cache.
