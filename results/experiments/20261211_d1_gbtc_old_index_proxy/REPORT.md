# GBTC : approximation de l’ancien indice, pas simple spot à 16 h

Le [10-K GBTC](https://www.sec.gov/Archives/edgar/data/1588489/000119312522053501/d289251d10k.htm) décrit l'ancien indice comme une moyenne des valeurs de l'indice multi-places au cours des 24 heures précédant 16 h New York. Comparer à six valorisations publiées : les trois fins d'année 2019–2021 du même rapport, et [mars](https://www.sec.gov/Archives/edgar/data/1588489/000156459021025329/gbtc-10q_20210331.htm), [juin](https://www.sec.gov/Archives/edgar/data/1588489/000156459021041930/gbtc-10q_20210630.htm) et [septembre](https://www.sec.gov/Archives/edgar/data/1588489/000156459021054757/gbtc-10q_20210930.htm) 2021 dans les rapports d'époque. Les références SEC ne sont pas introduites comme signaux avant dépôt.

| Approximation Bitstamp antérieure ou égale à 16 h NY | Erreur relative absolue moyenne | Maximum observé |
|---|---:|---:|
| Clôture horaire seule | 1,21 % | 2,75 % |
| Moyenne des 24 clôtures horaires | 0,17 % | 0,40 % |
| Approximation par prix typique HLC, pondérée au volume des 24 bougies | 0,15 % | 0,40 % |

La moyenne de clôtures est plus proche de la méthode d'époque ; la version pondérée est un témoin, pas l'indice lui-même. Six dates ne constituent pas une bande d'erreur garantie. Avec la [quantité BTC par part](../20261211_h1_gbtc_daily_coin_per_share/REPORT.md), la moyenne horaire peut servir à fabriquer un **proxy distinct de décote**, en comparant plusieurs dénominateurs et en laissant les cas proches de zéro inconnus. L'original sur toutes les dates et son heure de disponibilité restent à qualifier. Aucun fit ou score prédictif.

Rejouer `PYTHONPATH=. python audit.py points.csv` avec colonnes `date,old_index` transcrites des six dates des rapports, et l'archive Bitstamp H1. Pas de prix individuels redistribués, réserve intacte.
