# D1-192 FOOTCLOCK19B — compléter les archives CFTC de 2019

[Protocole](../../../research/s3r_d1/PROTOCOL_192_FOOTCLOCK19B.md) · [Code](../../../research/s3r_d1/footclock19b_d1_192.py) · [Manifestes et empreintes](metrics.json)

**26/27** éditions TFF Futures Only du deuxième semestre de situation 2019 appariées au contrat CME Bitcoin 133741. La [page du 2019-12-24](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf122419.htm) renvoie HTTP 404, non réessayée ; rupture de 14 jours à conserver. Avec [H1-264](../20261207_s3r_exotic_footclock19/REPORT.md), la couverture du millésime est **51/52** pour la date d'édition et les champs attendus. La date d'édition n'est toujours pas une preuve de l'instant de première publication, ni un historique exhaustif des révisions.

22 éditions du deuxième semestre ont un délai de trois jours ; les quatre exceptions sont :

| Situation | Date au pied de la page | Écart |
|---|---|---:|
| 2019-07-02 | [2019-07-08](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf070219.htm) | 6 j |
| 2019-10-15 | [2019-10-24](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf101519.htm) | 9 j |
| 2019-11-26 | [2019-12-02](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf112619.htm) | 6 j |
| 2019-12-31 | [2020-01-06](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/financial_lf123119.htm) | 6 j |

L'emploi d'un délai fixe de trois jours anticiperait même certains rapports hors rattrapage du début d'année ; il est exclu. Aucun ajustement, aucune bougie réservée ouverte. Cache de 2,87 Mo, replay sans réseau exact. Rejouer `python -m research.s3r_d1.footclock19b_d1_192 --out daily192` sur le cache.
