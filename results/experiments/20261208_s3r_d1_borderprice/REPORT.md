# D1-544 BORDERPRICE — prix à la frontière aux premières éditions 2021

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/borderprice_d1.py) · [Archive BLS](https://www.bls.gov/bls/news-release/ximpim.htm)

Quatre premières publications, toutes à 8 h 30 ET. Le communiqué précise que ces indices **ne sont pas désaisonnalisés**, contrairement aux variations mensuelles PPI comparées ici. Ce sont des prix, pas des volumes ni des surprises. Pas de jointure par mois observé comme horloge d'accès.

| Mois de référence | Imports %, total / hors carburants | Exports %, total / hors agriculture | PPI %, CVS | Entrée MXP − PPI |
|---|---:|---:|---:|---:|
| 2020-12 | [0.9 / 0.4](https://www.bls.gov/news.release/archives/ximpim_01142021.htm) | 1.1 / 1.3 | [0.3](https://www.bls.gov/news.release/archives/ppi_01152021.htm) | -24 h |
| 2021-01 | [1.4 / 0.8](https://www.bls.gov/news.release/archives/ximpim_02182021.htm) | 2.5 / 2.2 | [1.3](https://www.bls.gov/news.release/archives/ppi_02172021.htm) | 24 h |
| 2021-02 | [1.3 / 0.4](https://www.bls.gov/news.release/archives/ximpim_03162021.htm) | 1.6 / 1.5 | [0.5](https://www.bls.gov/news.release/archives/ppi_03122021.htm) | 95 h |
| 2021-03 | [1.2 / 0.8](https://www.bls.gov/news.release/archives/ximpim_04142021.htm) | 2.1 / 2 | [1](https://www.bls.gov/news.release/archives/ppi_04092021.htm) | 120 h |

Les signes sont tous positifs ; le lot distingue surtout la composition et l'ordre. MXP arrive avant PPI une fois et après trois fois ; aucun jour d'entrée commun. L'écart de mars est **95 h**, pas 96, à cause du passage de l'heure d'hiver à l'heure d'été entre les deux éditions. Dans la [publication du 18 février](https://www.bls.gov/news.release/archives/ximpim_02182021.htm), décembre passe de +0,9 à +1,0 % à l'import et de +1,1 à +1,3 % à l'export ; janvier export est ensuite retouché à +2,6 % dans l'édition d'avril. Les premières valeurs ne sont pas remplacées.

Nouveau lot de qualification, aucun prix BTC ni ajustement. Deux replays exacts, réserve fermée.
