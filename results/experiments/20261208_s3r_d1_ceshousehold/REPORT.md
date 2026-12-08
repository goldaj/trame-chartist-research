# D1-569 CESHOUSEHOLD — cinq réémissions sans effet sur le chiffre CES

Les cinq rejets pour réémission ménages sont réintégrables pour **le seul chiffre d’emploi non agricole**. Le texte et la différence des niveaux CVS du tableau B-1 concordent avec les *Highlights* CES du jour. Les éditions du 21 février 2020 corrigent le tableau A-5 des anciens combattants ; celles du 23 septembre corrigent les tableaux d’occupation A-8/9/13/14. Ne pas traiter ces rapprochements comme une validation de toutes les colonnes ménages ni comme des mesures indépendantes.

| Mois de référence | Changement net, en milliers | Bulletin | Corroboration datée |
|---|---:|---|---|
| 2019-11 | +266 | [2019-12-06](https://www.bls.gov/news.release/archives/empsit_12062019.htm) | [Highlights](https://www.bls.gov/ces/publications/highlights/2019/current-employment-statistics-highlights-11-2019.pdf#page=2) |
| 2019-12 | +145 | [2020-01-10](https://www.bls.gov/news.release/archives/empsit_01102020.htm) | [Highlights](https://www.bls.gov/ces/publications/highlights/2019/current-employment-statistics-highlights-12-2019.pdf#page=2) |
| 2020-01 | +225 | [2020-02-07](https://www.bls.gov/news.release/archives/empsit_02072020.htm) | [Highlights](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-01-2020.pdf#page=2) |
| 2020-02 | +273 | [2020-03-06](https://www.bls.gov/news.release/archives/empsit_03062020.htm) | [Highlights](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-02-2020.pdf#page=2) |
| 2020-03 | -701 | [2020-04-03](https://www.bls.gov/news.release/archives/empsit_04032020.htm) | [Highlights](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-03-2020.pdf#page=2) |

Onze des douze rejets de H1-648 sont maintenant corroborés. Le bulletin du 8 mai 2020, dont le chiffre CES a effectivement changé, reste écarté séparément. Ne pas antidater une correction et ne pas supposer que le support est suffisant avant un audit apparié. Les portes H1/D1 conservatrices sont conservées dans les métriques. Aucune courbe BTC chargée, aucun fit, aucun chiffre de prévision, réserve fermée.

Deux replays CPU exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python research/token_grammar/ceshousehold_d1.py` sur les préfixes épinglés. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/ceshousehold_d1.py).
