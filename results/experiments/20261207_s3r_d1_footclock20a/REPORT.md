# D1-194 FOOTCLOCK20A — calendrier des archives CFTC, janvier–juin 2020

[Protocole](../../../research/s3r_d1/PROTOCOL_194_FOOTCLOCK20A.md) · [Code](../../../research/s3r_d1/footclock20a_d1_194.py) · [Manifestes et empreintes](metrics.json)

**25/26** éditions TFF Futures Only du premier semestre de situation 2020 appariées à CME Bitcoin 133741. La [page du 2020-03-31](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf033120.htm) avait une erreur réseau consignée dans le cache ; pas de nouvelle requête ni d'interpolation, rupture de 14 jours. Parmi les éditions appariées : 24 décalées de trois jours, une de six ([situation 2020-06-30, édition 2020-07-06](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2020/futures/financial_lf063020.htm)). Cette date dérive du pied de page, qui ne constitue pas un historique de première mise à disposition ni de révisions.

Couverture cumulée 2018 → juin 2020 : 114/117 (hors second semestre 2020 et 2021, même s'ils disposent de points du premier pilote). Aucun ajustement, aucune bougie réservée ouverte. Cache de 2,56 Mo, replay sans réseau exact. Rejouer `python -m research.s3r_d1.footclock20a_d1_194 --out daily194` sur le cache.
