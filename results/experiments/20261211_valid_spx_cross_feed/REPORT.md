# VALID · Clôtures S&P 500 : différences de niveau, même token directionnel

L'[indice de clôture S&P 500 diffusé par FRED](https://fred.stlouisfed.org/series/SP500) et le [flux OHLC Yahoo](../20261211_world_gold_brent_spx_ohlc/REPORT.md) couvrent les **mêmes 1 259 séances** 2017–2021. Les clôtures concordent à **0,01 point d’indice** sur 1 251 séances. Il reste **8 différences**, avec un écart maximal de **5,29 points**. Ne pas traiter les cours comme identiques ni remplacer rétroactivement une source par l'autre.

Sur les **1 258 rendements** appariés, les deux flux donnent **exactement le même signe**, et le même mot baisse/neutre/hausse avec une bande fixe de **±0,1 %**. Ces deux alimentations ne sont donc pas deux signaux indépendants pour ces représentations. Le résultat ne signifie pas que les hauts/bas, les volumes, les ratios fins ou les dates de disponibilité coïncident. Aucun backtest de direction.

[Code](compare.py) · [Agrégats et SHA](metrics.json). Les cours ne sont pas redistribués.
