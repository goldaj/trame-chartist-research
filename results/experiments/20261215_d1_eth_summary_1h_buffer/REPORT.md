# J+1 : heure de marge avant minuit pour les résumés Binance BTC/ETH

Protocole [gelé avant calcul](PROTOCOL.md). Cible BTC/USD Bitstamp, origine minuit UTC ; mêmes dates, mêmes cibles, même référence TWIN et même cadence pour toutes les branches. Les résumés Binance BTC/ETH USDT sont formés soit à minuit (nominal), soit sur les clôtures H1 de 23 h UTC de chaque jour (marge d'une heure), soit à J−1. Les 184 et 365 origines ont leurs deux horloges exactes ; échantillons TRAIN de 135/319 jours après séparation de 20 jours. Les statistiques de normalisation sont ajustées en TRAIN seulement. Pas d'accès à la réserve.

| Branche | 2020 S2 (184) | 2021 (365) |
|---|---:|---:|
| TWIN | 55,903 % | 55,698 % |
| BTC seul, nominal | 55,407 % | 55,671 % |
| BTC + ETH, nominal | 56,151 % | 56,060 % |
| BTC seul, marge 1 h | 57,887 % | 55,149 % |
| BTC + ETH, marge 1 h | **58,730 %** | **56,354 %** |
| BTC + ETH, J−1 | 54,911 % | 53,078 % |

Le duo à 23 h dépasse TWIN de +2,827/+0,656 points, mais ses intervalles appariés par blocs dans [les métriques](metrics.json) descendent à −0,794/−3,187 points. Par rapport au duo nominal : +2,579/+0,294 points, bornes basses −0,183/−2,160. Par rapport au BTC seul à 23 h : +0,843/+1,205, bornes basses −2,496/−2,521. Sans preuve d'un gain robuste, ne pas sélectionner l'horaire sur ces seuls scores. Brier du duo 23 h : 0,23840/0,24461, contre 0,24110/0,24991 pour TWIN ; contre le duo nominal, il se dégrade en 2020 S2 et est pratiquement identique en 2021. Une marge d'une heure sépare l'horloge de marché de l'origine ; aucune heure historique de réception n'a été mesurée.

## Rejeu

Depuis la racine du moteur TRAME avec les sources nommées dans le protocole et épinglées dans [check.py](check.py) : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-volume-phase> <pilote-H1-ETH-area> <pins-H1> <Binance-BTC-D1> <Binance-ETH-D1> <répertoires-sources-H1...>`. Le test de minuit a aussi passé avant le calcul. Un simple conflit de nom Python (`N` local et global) a été corrigé avant la première exécution aboutie ; aucune règle expérimentale modifiée.