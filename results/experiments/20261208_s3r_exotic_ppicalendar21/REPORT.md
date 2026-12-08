# H1-615 · PPICALENDAR21

Les huit annonces d’origine de janvier à août complètent les quatre de [H1-614](../20261208_s3r_exotic_ppioutputlead/REPORT.md), soit **12/12 annonces de 2021** au [calendrier BLS](https://www.bls.gov/ppi/detailed-report/ppi-detailed-report-january-2021.pdf#page=3), pour les observations de décembre 2020 à novembre 2021. Les huit titres PPI précèdent G.17 du même mois. Trois couples paraissent le même jour mais avec embargos séparés de 45 minutes et origines admissibles séparées d’une heure à marge égale. Date seule insuffisante pour une jointure H1.

| Mois | PPI total | Biens | Services | Hors alim., énergie et marges commerciales | G.17 total | Écart des origines |
|---|---:|---:|---:|---:|---:|---:|
| [2020-12](https://www.bls.gov/news.release/archives/ppi_01152021.htm) | +0,3 % | +1,1 % | -0,1 % | +0,4 % | [+1,6 %](https://www.federalreserve.gov/releases/g17/20210115/g17.pdf#page=1) | 1 h |
| [2021-01](https://www.bls.gov/news.release/archives/ppi_02172021.htm) | +1,3 % | +1,4 % | +1,3 % | +1,2 % | [+0,9 %](https://www.federalreserve.gov/releases/g17/20210217/g17.pdf#page=1) | 1 h |
| [2021-02](https://www.bls.gov/news.release/archives/ppi_03122021.htm) | +0,5 % | +1,4 % | +0,1 % | +0,2 % | [-2,2 %](https://www.federalreserve.gov/releases/g17/20210316/g17.pdf#page=1) | 96 h |
| [2021-03](https://www.bls.gov/news.release/archives/ppi_04092021.htm) | +1,0 % | +1,7 % | +0,7 % | +0,6 % | [+1,4 %](https://www.federalreserve.gov/releases/g17/20210415/g17.pdf#page=1) | 145 h |
| [2021-04](https://www.bls.gov/news.release/archives/ppi_05132021.htm) | +0,6 % | +0,6 % | +0,6 % | +0,7 % | [+0,7 %](https://www.federalreserve.gov/releases/g17/20210514/g17.pdf#page=1) | 25 h |
| [2021-05](https://www.bls.gov/news.release/archives/ppi_06152021.htm) | +0,8 % | +1,5 % | +0,6 % | +0,7 % | [+0,8 %](https://www.federalreserve.gov/releases/g17/20210615/g17.pdf#page=1) | 1 h |
| [2021-06](https://www.bls.gov/news.release/archives/ppi_07142021.htm) | +1,0 % | +1,2 % | +0,8 % | +0,5 % | [+0,4 %](https://www.federalreserve.gov/releases/g17/20210715/g17.pdf#page=1) | 25 h |
| [2021-07](https://www.bls.gov/news.release/archives/ppi_08122021.htm) | +1,0 % | +0,6 % | +1,1 % | +0,9 % | [+0,9 %](https://www.federalreserve.gov/releases/g17/20210817/g17.pdf#page=1) | 121 h |

En février 2021, production −2,2 % et prix +0,5 %, mais le désaccord n’est qualifiable qu’à partir de G.17. L’annonce PPI du 17 février mentionne un recalcul des facteurs saisonniers ; les chiffres ainsi modifiés ne doivent pas remplacer la série disponible au 15 janvier. Conserver les premières lectures, les garde-fous de publication et la distinction entre la demande finale et la composition des industries. Aucun modèle, aucune réserve. Deux replays déterministes : `python -m research.token_grammar.ppicalendar21_h1`. [Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/ppicalendar21_h1.py)
