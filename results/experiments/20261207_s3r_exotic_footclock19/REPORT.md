# H1-264 FOOTCLOCK19 — tempo du rattrapage CFTC, janvier–juin 2019

[Protocole](../../../research/s3r_exotic/PROTOCOL_264_FOOTCLOCK19.md) · [Code](../../../research/s3r_exotic/footclock19_h1_264.py) · [Manifestes et empreintes](metrics.json)

**25/25** éditions TFF Futures Only de l'archive CFTC ont été appariées pour ce semestre de situation au contrat CME Bitcoin 133741. La fenêtre inscrite au protocole reste inchangée : son estimation de 26 a été corrigée avant acquisition, car la semaine du Nouvel An a une situation au 31 décembre 2018 auditée dans D1-187. Les 25 datent du 8 janvier au 25 juin, avec 24 intervalles contigus de sept jours. Pas de marqueur correctif explicite détecté ; ce contrôle n'établit pas l'historique précis des versions.

Seize éditions ont un pied daté à trois jours ; les neuf autres :

| Situation | Date au pied de la page | Écart |
|---|---|---:|
| 2019-01-08 | [2019-02-08](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf010819.htm) | 31 j |
| 2019-01-15 | [2019-02-12](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf011519.htm) | 28 j |
| 2019-01-22 | [2019-02-15](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf012219.htm) | 24 j |
| 2019-01-29 | [2019-02-19](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf012919.htm) | 21 j |
| 2019-02-05 | [2019-02-22](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf020519.htm) | 17 j |
| 2019-02-12 | [2019-02-26](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf021219.htm) | 14 j |
| 2019-02-19 | [2019-03-01](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf021919.htm) | 10 j |
| 2019-02-26 | [2019-03-05](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf022619.htm) | 7 j |
| 2019-03-26 | [2019-04-03](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf032619.htm) | 8 j |

L'[avis de rattrapage CFTC](https://www.cftc.gov/PressRoom/PressReleases/7864-19) et ces archives rendent une jointure à trois jours intenable sur ce semestre. Les éditions restent des dates de document et non des minutes de première diffusion. Une éventuelle étude D1 devra traiter explicitement cette différence et les éditions qui se télescopent. Aucune bougie ni entraînement ; pas de score.

2,74 Mo de pages en cache, sans redistribution. Tests de date/contrat/pied/valeur du collecteur D1-183, replay sans réseau avec métriques identiques. Rejouer `python -m research.s3r_exotic.footclock19_h1_264 --out exotic264` sur le cache (ajouter `--fetch` uniquement pour reconstituer des pages absentes).
