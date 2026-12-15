# H+1 · Les mèches relatives entre places ne départagent pas les heures

Comparer hauts et bas en proportion de **leur propre ouverture** distingue des bougies qui ont exactement la même direction et amplitude de clôture. Il n'est pas nécessaire de traiter USD et USDT comme interchangeables en niveau. Sur ces historiques, le nouveau contraste n'aide pas à prévoir le signe Bitstamp.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Rendements et amplitudes simples | 56,738 % | 53,836 % |
| Mèches relatives à t−1h | 56,617 % | 53,776 % |
| Mèches internes Bitstamp | 56,625 % | 53,539 % |
| Mèches relatives retardées de 24h | 56,738 % | 53,797 % |

Le vrai contraste fait 71 réparations/89 dommages en 2020 et 102/105 en 2021 (2021 IC apparié par semaines −0,430 à +0,322 pp vs CUT). Il apporte un Brier très légèrement plus faible que CUT en 2021, mais le bras simple fait mieux (0,248091 contre 0,248094). Ni avantage sur le témoin retardé en précision équilibrée, ni avantage démontré à t−1h. Ne pas optimiser les fenêtres sur ces lots.

8 649 origines TRAIN 2019; 8 692/8 760 et 8 697/8 759 couvertes, CUT inchangé ailleurs. Le calcul refuse les lignes à durée non canonique, une en 2019, trois en 2020 et quatre en 2021. Comparaison OHLC et causalité couvertes par les fixtures. [Protocole](PROTOCOL.md) gelé au commit `2ad27026155927bceb0ccb08507d8c39e2fb7d05` ; clarification : IC apparié **par semaines UTC**, comme calculé par le code. Rejeu : `python check.py <cache-prix> <CUT> ../20261215_h1_cross_venue_close_shape/check.py ../20261215_h1_trade_size_regime/check.py`. [Résultats agrégés](metrics.json), [code](check.py). Réserve fermée.