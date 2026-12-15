# WORLD · ETH/BTC à J+1 : l’historique long aide une année, pas l’autre

[Bitstamp](https://www.bitstamp.net/api/) spot ETH/BTC, fenêtres quotidiennes UTC contiguës, 1 598 clôtures admissibles. Une bougie de fin d’année rejetée car sa clôture est en 2022. Même paire et mêmes fenêtres de test, deux entraînements : 856 cas en 2017–19, 365 cas en 2019 seul.

| Train / lot | Rendements seuls | Boucle stricte | Boucle libre |
|---|---:|---:|---:|
| Long / 2020, 366 j | 49,301 % | 49,794 % | 49,762 % |
| Court / 2020, 366 j | 52,215 % | 51,740 % | 53,206 % |
| Long / 2021, 365 j | 53,699 % | 50,605 % | 54,445 % |
| Court / 2021, 365 j | 50,310 % | 49,992 % | 50,399 % |

Le modèle de rendements long est moins exact en 2020 (−2,914 points), meilleur en 2021 (+3,389) ; son Brier est plus faible dans les deux lots. La durée et l’époque diffèrent, pas de conclusion générale « plus court » ou « plus long ». La boucle stricte, à train long, répare 24/13 cas et en dégrade 22/24 ; IC95 comparatifs [−2,828 ; +4,148] et [−6,480 ; +0,672] points. La boucle libre ne présente pas de gain robuste non plus. La persistance binaire est 52,955 % en 2020 et 48,614 % en 2021. Ne pas traiter la différence entre ce test et le test H+1 Binance comme un pur effet de l’échéance : la place et la longueur de TRAIN changent aussi.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py répertoire-des-JSON-Bitstamp-ETHBTC`. Empreintes et agrégats dans metrics.json. Ni prix ni cas individuels, réserve fermée.
